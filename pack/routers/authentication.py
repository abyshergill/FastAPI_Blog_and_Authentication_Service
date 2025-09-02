from fastapi import Depends, status, HTTPException, APIRouter, Request, Response
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
from jose import jwt, JWTError

from .. import schemas, database, models, hashing

from ..oauth2password import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    REFRESH_TOKEN_EXPIRE_MINUTES,
    create_access_token,
    SECRET_KEY,
    ALGORITHM,
    get_current_user
    )



router = APIRouter(
    #prefix="/authentication",
    tags=['User Section']
)

get_db = database.get_db
Hash = hashing.Hash

@router.post("/login", response_model=schemas.Token)
async def login_for_access_token(response : Response, request: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == request.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username",
            headers={"WWW-Authenticate": "Bearer"},
        )
    check_password = Hash.verify(user.password, request.password)
    if not check_password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
# ====== Adding refresh token because if i make with access token when i refresh the token it forogt everythign
    # ==> Refresh token with a longer expiration because access token is short lived
    refresh_token_expires = timedelta(minutes=REFRESH_TOKEN_EXPIRE_MINUTES)
    refresh_token = create_access_token(
        data={"sub": user.username}, expires_delta=refresh_token_expires
    )
    refresh_token_payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
    jti = refresh_token_payload.get("jti")
    exp_timestamp = refresh_token_payload.get("exp")
    expires_at = datetime.fromtimestamp(exp_timestamp)

    new_revoked = models.RevokedToken(
        jti=jti,
        user_id=user.id,
        expires_at=expires_at
    )
    db.add(new_revoked)
    db.commit()
    db.refresh(new_revoked)

    #==> Set the refresh token in an HTTP-only cookie ==> Secure = True in production with https
    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=False, # ==> Use secure=True in production with HTTPS
        samesite="lax",
    )  
    return {
        "access_token": access_token, 
        "token_type": "bearer"}

@router.post("/token/refresh")
async def refresh_access_token(request: Request, db: Session = Depends(get_db)):
    refresh_token = request.cookies.get("refresh_token")
    if not refresh_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token missing")

    try:
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        jti = payload.get("jti")
        if username is None or jti is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")

        user = get_user_by_username(db, username=username)
        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User associated with token not found")

        is_revoked = db.query(models.RevokedToken).filter(models.RevokedToken.jti == jti).first()
        if is_revoked:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token is revoked")

    except JWTError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Invalid refresh token: {e}")
    except HTTPException:
        raise
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    new_access_token = create_access_token(data={"sub": username}, expires_delta=access_token_expires)

    return JSONResponse(content={"access_token": new_access_token, "token_type": "bearer"})

@router.post("/logout")
async def logout(response: Response, request: Request, db: Session = Depends(get_db)):
    refresh_token = request.cookies.get("refresh_token")
    if not refresh_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token missing")
    
    try:
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        jti = payload.get("jti")
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

    revoked_token = db.query(models.RevokedToken).filter(models.RevokedToken.jti == jti).first()
    if revoked_token:
        db.delete(revoked_token)
        db.commit()
    
    response.delete_cookie(key="refresh_token")
    
    return {"message": "Logout successful"}
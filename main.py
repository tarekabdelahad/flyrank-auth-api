
import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Depends, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from supabase import create_client

load_dotenv()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

app = FastAPI(title="FlyRank Auth API")

security = HTTPBearer()


class AuthRequest(BaseModel):
    email: str
    password: str
class LogoutRequest(BaseModel):
    refresh_token: str

def verify_token(
    credentials: HTTPAuthorizationCredentials = Security(security)
):
    token = credentials.credentials

    try:
        user = supabase.auth.get_user(token)
        return user
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )


@app.get("/")
def home():
    return {"message": "Server running and connected to Supabase"}


@app.post("/auth/signup", status_code=201)
def signup(data: AuthRequest):
    try:
        response = supabase.auth.sign_up({
            "email": data.email,
            "password": data.password
        })
        return {"user": response.user}
    except Exception:
        raise HTTPException(status_code=400, detail="Signup failed")


@app.post("/auth/login")
def login(data: AuthRequest):
    try:
        response = supabase.auth.sign_in_with_password({
            "email": data.email,
            "password": data.password
        })

        if not response.session:
            raise HTTPException(status_code=401, detail="Login failed")

        return {
            "access_token": response.session.access_token,
            "refresh_token": response.session.refresh_token
        }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid login credentials")


@app.post("/auth/logout", status_code=204)
def logout(
    data: LogoutRequest,
    credentials: HTTPAuthorizationCredentials = Security(security)
):
    token = credentials.credentials

    try:
        supabase.auth.set_session(token, data.refresh_token)
        supabase.auth.sign_out()
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Logout failed"
        )

    return None


@app.get("/public/info")
def public_info():
    return {
        "message": "This endpoint is public",
        "status": "accessible without authentication"
    }


@app.get("/protected/profile")
def protected_profile(user=Depends(verify_token)):
    return {
        "message": "Authenticated successfully",
        "user": user.user.email
    }

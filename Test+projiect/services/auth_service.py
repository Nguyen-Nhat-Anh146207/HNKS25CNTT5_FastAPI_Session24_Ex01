from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import User, Role
from utlis import (
    hash_password,
    verify_password,
    create_access_token
)


def register_user(
    username: str,
    email: str,
    password: str,
    db: Session
):
    existing_user = db.query(User).filter(
        User.username == username
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    existing_email = db.query(User).filter(
        User.email == email
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    role = db.query(Role).filter(
        Role.name == "user"
    ).first()

    if not role:
        role = Role(name="user")
        db.add(role)
        db.commit()
        db.refresh(role)

    user = User(
        username=username,
        email=email,
        password_hash=hash_password(password),
        role_id=role.id
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def login_user(
    username: str,
    password: str,
    db: Session
):
    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    if not verify_password(
        password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return create_access_token(
        user_id=user.id,
        role=user.role.name
    )

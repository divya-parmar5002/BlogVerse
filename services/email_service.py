from fastapi_mail import FastMail,MessageSchema
from config.mail_config import conf


async def send_reset_email(
        email: str,
        reset_link: str
):
    message = MessageSchema(
        subject="Reset Password",
        recipients=[email],
        body=f"""
        Click the link below to reset your password:
        {reset_link}
        """,
        subtype="plain"
    )
    fm=FastMail(conf)
    await fm.send_message(message)
  

import json 
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType

def get_all_users():
    with open("src/data/users.json", 'r') as p:
        return json.load(p)

file_path = "src/data/products.json"

def get_all_products():
    with open(file_path, 'r') as p:
        return json.load(p)
    
def create_product(products):
    with open(file_path, 'w') as p:
        json.dump(products, p)


email_conf = ConnectionConfig(
    MAIL_USERNAME = "bhuiyansiam077@gmail.com",
    MAIL_PASSWORD = "jeqg fbzo kmsv zuaz",
    MAIL_FROM = "bhuiyansiam077@gmail.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="Fastapi course demo",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)



async def send_mail(email: str):
    body = """<p>Hi, your order is placed successfully!</p> """

    message = MessageSchema(
        subject="Order confirmation",
        recipients=[email],
        body=body,
        subtype=MessageType.html
    )

    fm = FastMail(email_conf)
    await fm.send_message(message)
    print("Email sent successfully!")
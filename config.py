class Config:
    SECRET_KEY = 'dm-tech-hotel-pos-small'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True

    # Hotel Details
    HOTEL_NAME = 'Disha Mozhina Hotel'
    HOTEL_ADDRESS = 'Main Road, Chennai'
    HOTEL_PHONE = '9876543210'
    HOTEL_GSTIN = '33ABCDE1234F1Z5'
    TAX_PERCENT = 5.0

    # Demo mode (OTP illama direct login)
    OTP_ENABLED = False
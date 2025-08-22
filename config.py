from typing import Final
from dotenv import load_dotenv
import os

load_dotenv()


class Secrets:
    USER_NAME_ADMIN: Final[str] = os.getenv('USER_NAME_ADMIN')
    USER_NAME_WSA: Final[str] = os.getenv('USER_NAME_WSA')
    USER_NAME_LEAD: Final[str] = os.getenv('USER_NAME_LEAD')
    USER_NAME_BUYER: Final[str] = os.getenv('USER_NAME_BUYER')
    USER_NAME_ANALYTIC: Final[str] = os.getenv('USER_NAME_ANALYTIC')
    PASSWORD: Final[str] = os.getenv('PASSWORD')
    TOKEN: Final[str] = os.getenv('TOKEN')
    PROJECT_CODE = os.getenv('QASE_PROJECT')
    API_TOKEN = os.getenv('QASE_API_TOKEN')

class URL:
    BASE_URL = 'https://qa-desk.stand.praktikum-services.ru/'
    INDEX_PAGE = f'{BASE_URL}/sign-in'
    CAMPAIGN_PAGE = f'{BASE_URL}/campaigns'
    PROFILE_PAGE = f'{BASE_URL}/profile'
    WORKSPACE_PAGE = f'{BASE_URL}/workspaces'

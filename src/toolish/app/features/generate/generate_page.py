import flet as ft

from ...components.menu_card import menu_card
from .fake_user.page import FakeUserPage
from .random.page import RandomPage


class GeneratePage:
    def __init__(self, change_content):

        self.change_content = change_content

    def build(self):

        return ft.Column(
            [
                menu_card(
                    ft.Icons.CASINO,
                    "随机数生成器",
                    "生成随机整数",
                    lambda e: self.change_content(RandomPage().build()),
                ),
                menu_card(
                    ft.Icons.PERSON,
                    "假用户生成器",
                    "生成假用户信息",
                    lambda e: self.change_content(FakeUserPage().build()),
                ),
                menu_card(
                    ft.Icons.TEXT_SNIPPET,
                    "占位文本生成器",
                    "生成中文和英文占位文本",
                    lambda e: self.change_content(RandomPage().build()),
                ),
            ],
            spacing=4,
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            expand=True,
        )

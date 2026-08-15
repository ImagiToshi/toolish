import flet as ft

from ...components.menu_card import menu_card


class ConvertPage:
    def __init__(self, change_content):

        self.change_content = change_content

    def build(self):

        return ft.Column(
            [
                menu_card(
                    ft.Icons.AUTO_AWESOME,
                    "大爆炸",
                    "基于语义的中文文本分词",
                    # lambda e: self.change_content(RandomPage().build()),
                    lambda e: print("Convert"),
                ),
            ],
            spacing=4,
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            expand=True,
        )

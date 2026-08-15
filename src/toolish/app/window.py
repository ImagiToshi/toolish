import flet as ft

from toolish.app.components.sidebar import Sidebar
from toolish.app.features.convert.convert_page import ConvertPage
from toolish.app.features.generate.generate_page import GeneratePage


class App:
    def __init__(self, page: ft.Page):

        self.page = page

    def run(self):
        # 所有侧边栏中可切换的界面
        self.pages = [
            self.home_page(),
            GeneratePage(self.change_content).build(),
            ConvertPage(self.change_content).build(),
        ]

        self.content = ft.Container(content=self.pages[0], expand=True, padding=20)

        sidebar = Sidebar(self.change_page)

        self.page.add(
            ft.Row([sidebar, ft.VerticalDivider(width=1), self.content], expand=True)
        )

    def home_page(self):

        return ft.Column(
            [
                ft.Text("主页", size=30, weight=ft.FontWeight.BOLD),
            ],
            spacing=4,
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.START,
        )

    def change_page(self, e):

        index = e.control.selected_index

        self.content.content = self.pages[index]

        self.content.update()

    def change_content(self, content):

        self.content.content = content

        self.content.update()

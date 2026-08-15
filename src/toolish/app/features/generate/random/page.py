import flet as ft

from .logic import random_number


class RandomPage:
    def __init__(self):

        self.result = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=10,
        )

    def build(self):

        self.min_input = ft.TextField(
            label="最小值",
            value="0",
            keyboard_type=ft.KeyboardType.NUMBER,
            expand=True,
        )

        self.max_input = ft.TextField(
            label="最大值",
            value="1024",
            keyboard_type=ft.KeyboardType.NUMBER,
            expand=True,
        )

        self.count_input = ft.TextField(
            label="生成数量",
            value="1",
            keyboard_type=ft.KeyboardType.NUMBER,
            expand=True,
        )

        button = ft.FloatingActionButton(
            icon=ft.Icons.ROCKET_LAUNCH,
            content="生成",
            on_click=self.generate,
        )

        settings = ft.Row(
            [
                self.min_input,
                self.max_input,
                self.count_input,
            ],
            spacing=10,
        )

        content = ft.Stack(
            expand=True,
            controls=[
                ft.Column(
                    [
                        ft.Text(
                            "随机数生成器",
                            size=30,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Divider(),
                        settings,
                        self.result,
                    ],
                    spacing=20,
                    expand=True,
                ),
                ft.Container(
                    content=button,
                    right=0,
                    bottom=0,
                ),
            ],
        )

        return ft.Container(
            content=content,
            expand=True,
            padding=5,
        )

    def result_card(self, value):

        return ft.Card(
            content=ft.Container(
                content=ft.Row(
                    [
                        ft.Icon(
                            ft.Icons.CASINO,
                            size=30,
                        ),
                        ft.Text(
                            str(value),
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            selectable=True,
                        ),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=10,
            ),
        )

    def generate(self, e):

        try:
            minimum = int(self.min_input.value)

            maximum = int(self.max_input.value)

            count = int(self.count_input.value)

            self.result.controls.clear()

            for _ in range(count):
                value = random_number(
                    minimum,
                    maximum,
                )

                self.result.controls.append(self.result_card(value))

        except ValueError:
            self.result.controls.clear()

        self.result.update()

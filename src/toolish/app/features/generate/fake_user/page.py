import flet as ft

from .logic import FakeUserGenerator


class FakeUserPage:
    def __init__(self):

        self.result = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=15,
        )

    def build(self):

        self.locale = ft.Dropdown(
            label="地区",
            value="zh_CN",
            options=[
                ft.dropdown.Option("zh_CN", "中国"),
                ft.dropdown.Option("ja_JP", "日本"),
                ft.dropdown.Option("ko_KR", "韩国"),
                ft.dropdown.Option("en_US", "美国"),
                ft.dropdown.Option("en_GB", "英国"),
                ft.dropdown.Option("fr_FR", "法国"),
                ft.dropdown.Option("de_DE", "德国"),
                ft.dropdown.Option("es_ES", "西班牙"),
                ft.dropdown.Option("pt_PT", "葡萄牙"),
                ft.dropdown.Option("it_IT", "意大利"),
                ft.dropdown.Option("ru_RU", "俄罗斯"),
                ft.dropdown.Option("pt_BR", "巴西"),
            ],
            expand=True,
        )

        self.gender = ft.Dropdown(
            label="性别",
            value="random",
            options=[
                ft.dropdown.Option("random", "随机"),
                ft.dropdown.Option("male", "男"),
                ft.dropdown.Option("female", "女"),
            ],
            expand=True,
        )

        self.count = ft.TextField(
            label="数量",
            value="1",
            keyboard_type=ft.KeyboardType.NUMBER,
            expand=True,
        )

        self.adult_only = ft.Checkbox(
            label="仅生成成年人",
            value=False,
        )

        button = ft.FloatingActionButton(
            icon=ft.Icons.ROCKET_LAUNCH,
            content="生成",
            on_click=self.generate,
        )

        return ft.Container(
            content=ft.Stack(
                expand=True,
                controls=[
                    ft.Column(
                        [
                            ft.Text(
                                "假用户生成器",
                                size=30,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Divider(),
                            ft.Row(
                                [
                                    self.locale,
                                    self.gender,
                                    self.count,
                                ],
                                spacing=10,
                            ),
                            self.adult_only,
                            ft.Container(
                                content=self.result,
                                expand=True,
                            ),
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
            ),
            expand=True,
            padding=5,
        )

    def result_card(self, user):

        return ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Icon(
                                    ft.Icons.PERSON,
                                    size=40,
                                ),
                                ft.Text(
                                    user["姓名"],
                                    size=24,
                                    weight=ft.FontWeight.BOLD,
                                    selectable=True,
                                ),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        ft.Divider(),
                        ft.Text(
                            f"性别：{user['性别']}",
                            selectable=True,
                        ),
                        ft.Text(
                            f"生日：{user['生日']}",
                            selectable=True,
                        ),
                        ft.Text(
                            f"手机号：{user['手机号']}",
                            selectable=True,
                        ),
                        ft.Text(
                            f"地址：{user['地址']}",
                            selectable=True,
                        ),
                        ft.Text(
                            f"职业：{user['职业']}",
                            selectable=True,
                        ),
                        ft.Text(
                            f"公司：{user['公司']}",
                            selectable=True,
                        ),
                    ],
                    spacing=8,
                ),
                padding=20,
            ),
        )

    def generate(self, e):

        generator = FakeUserGenerator(locale=self.locale.value or "zh_CN")

        if self.gender.value == "random":
            gender = None

        else:
            gender = self.gender.value

        try:
            count = int(self.count.value)

            if count <= 0:
                return

        except ValueError:
            return

        self.result.controls.clear()

        for _ in range(count):
            user = generator.generate_user(
                gender=gender,
                adult_only=bool(self.adult_only.value),
            )

            self.result.controls.append(self.result_card(user))

        self.result.update()

import flet as ft


def menu_card(icon, title, description, on_click):

    return ft.Card(
        content=ft.Container(
            content=ft.Row(
                [
                    ft.Icon(
                        icon,
                        size=32,
                    ),
                    ft.Column(
                        [
                            ft.Text(
                                title,
                                size=16,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Text(
                                description,
                                size=12,
                            ),
                        ],
                        spacing=2,
                        expand=True,
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=12,
            on_click=on_click,
        ),
    )

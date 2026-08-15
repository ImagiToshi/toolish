import flet as ft

from toolish.app.window import App


def main(page: ft.Page):
    page.title = "Toolish"
    page.fonts = {
        "Noto Sans": "fonts/NotoSansSC-Regular.ttf",
    }
    page.theme = ft.Theme(font_family="Noto Sans")
    app = App(page)
    app.run()


if __name__ == "__main__":
    ft.run(main)

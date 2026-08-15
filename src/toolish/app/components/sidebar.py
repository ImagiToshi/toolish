import flet as ft


class Sidebar(ft.NavigationRail):
    def __init__(self, on_change):

        super().__init__(
            selected_index=0,
            label_type=ft.NavigationRailLabelType.ALL,
            min_width=80,
            destinations=[
                ft.NavigationRailDestination(
                    icon=ft.Icons.HOME_OUTLINED,
                    selected_icon=ft.Icons.HOME,
                    label="主页",
                ),
                ft.NavigationRailDestination(
                    icon=ft.Icons.AUTO_FIX_HIGH_OUTLINED,
                    selected_icon=ft.Icons.AUTO_FIX_HIGH_ROUNDED,
                    label="生成",
                ),
                ft.NavigationRailDestination(
                    icon=ft.Icons.CHANGE_CIRCLE_OUTLINED,
                    selected_icon=ft.Icons.CHANGE_CIRCLE,
                    label="转换",
                ),
            ],
            on_change=on_change,
        )

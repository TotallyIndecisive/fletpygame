# 19-02-26[Thursday] - flet and pygame music player revision
# basic understanding project for learning purposes
# by: @TotallyIndecisive

import flet as ft

def main(page: ft.Page):
    page.title = "Flet Music Player"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    volume_up = ft.ElevatedButton("+", on_click=lambda _: print("Volume Increase button clicked!"))
    volume_down = ft.ElevatedButton("-", on_click=lambda _: print("Volume Decrease button clicked!"))

    page.add(
        ft.dropdown.Dropdown(
            options=[
                ft.dropdown.DropdownOption(volume_down, "Volume Down"),
                ft.dropdown.DropdownOption(volume_up, "Volume Up"),
            ],
        ),
        volume_up,
        volume_down,
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.IconButton(ft.Icons.PLAY_ARROW, icon_color=ft.Colors.GREEN),
                ft.Text("Welcome to the Flet Music Player!", size=30, weight=ft.FontWeight.BOLD),
                ft.IconButton(ft.Icons.STOP, icon_color=ft.Colors.RED)
            ]
        )
    )
        

if __name__ == "__main__":
    ft.app(main)  # Run the flet app to start the music player
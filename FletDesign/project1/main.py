import flet as ft

def main(page: ft.Page):
    page.title = "Salavat Shomar"
    #page.theme_mode=ft.ThemeMode.LIGHT
    page.bgcolor="#590A5C"
    page.window.width=300
    page.window.height=100
    
    b1=ft.IconButton(icon=ft.Icons.MALE)
    b2=ft.IconButton(icon=ft.Icons.FEMALE)
    
    row1=ft.Row(controls=[b1,b2],alignment=ft.MainAxisAlignment.CENTER)
    
    page.add(row1)
    

ft.run(main)
import flet as ft
from models import intoDB


def main(page: ft.Page):
    
    
    def exitFunction(e):
        page.window.close()
    
    def submitFunction(e):
        intoDB(tf1.value,tf2.value,age.value)
        tf1.value=""
        tf2.value=""
        age.value=0
        
        
    page.title="My App"
    page.bgcolor="#3369DE"
    page.window.width=400
    page.window.height=300
    
    tf1=ft.TextField(label="Firstname:")
    r2=ft.Row(controls=[tf1],alignment=ft.MainAxisAlignment.CENTER)
    
    tf2=ft.TextField(label="Lastname:")
    r3=ft.Row(controls=[tf2],alignment=ft.MainAxisAlignment.CENTER)

    
    age=ft.TextField(label="Age:",keyboard_type=ft.KeyboardType.NUMBER)
    r4=ft.Row(controls=[age],alignment=ft.MainAxisAlignment.CENTER)

    
    btn1=ft.Button("Submit",bgcolor="#142C60",on_click=submitFunction)
    btn2=ft.Button("Cancel",bgcolor="#F30909",on_click=exitFunction)
    r1=ft.Row(controls=[btn1,btn2],alignment=ft.MainAxisAlignment.CENTER)
    
    cl1=ft.Column(controls=[r2,r3,r4,r1])
    page.add(cl1)

        




ft.run(main)
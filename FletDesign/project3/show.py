import flet as ft
from models import fromDB

def main(page: ft.Page):
    page.title = "Show Database"
    data = fromDB()  

    columns = [
        ft.DataColumn(label=ft.Text("Firstname")),
        ft.DataColumn(label=ft.Text("Lastname")),
        ft.DataColumn(label=ft.Text("Age")),
    ]

    # Create rows dynamically from database data
    rows = []
    for person in data:
        # Assuming person is a Person object with attributes
        rows.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(person.firstname)),
                    ft.DataCell(ft.Text(person.lastname)),
                    ft.DataCell(ft.Text(str(person.age))),  # Convert age to string
                ]
            )
        )

    # Create the DataTable with dynamic rows
    dt = ft.DataTable(
        columns=columns,
        rows=rows,
    )
    
    page.add(dt)

ft.run(main)
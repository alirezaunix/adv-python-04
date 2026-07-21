import flet as ft


def build_todo(page: ft.Page) :
    page.title = "ToDo App"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.ADAPTIVE

    task_states= []
    tasks = ft.Column()
    items_left = ft.Text("0 items left")
    tab_labels = ["all", "active", "completed"]

    def refresh_tasks() -> None:
        selected_status = tab_labels[filter_tabs.selected_index]
        active_count = 0

        for state in task_states:
            completed = state["completed"]
            task_control = state["control"]
            task_control.visible = (
                selected_status == "all"
                or (selected_status == "active" and not completed)
                or (selected_status == "completed" and completed)
            )
            if not completed:
                active_count += 1

        items_left.value = f"{active_count} active item(s) left"

    def update_ui() -> None:
        refresh_tasks()
        page.update()

    def create_task(task_name: str) -> ft.Column:
        display_task = ft.Checkbox(value=False, label=task_name)
        edit_name = ft.TextField(expand=1)
        task_control = ft.Column()
        state: dict[str, object] = {"control": task_control, "completed": False}

        def edit_clicked(e) -> None:
            edit_name.value = display_task.label
            display_view.visible = False
            edit_view.visible = True
            page.update()

        def save_clicked(e) -> None:
            display_task.label = edit_name.value
            display_view.visible = True
            edit_view.visible = False
            page.update()

        def status_changed(e) -> None:
            state["completed"] = bool(display_task.value)
            update_ui()

        def delete_clicked(e) -> None:
            task_states.remove(state)
            tasks.controls.remove(task_control)
            update_ui()

        display_task.on_change = status_changed
        display_view = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                display_task,
                ft.Row(
                    spacing=0,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.CREATE_OUTLINED,
                            tooltip="Edit To-Do",
                            on_click=edit_clicked,
                        ),
                        ft.IconButton(
                            icon=ft.Icons.DELETE_OUTLINE,
                            tooltip="Delete To-Do",
                            on_click=delete_clicked,
                        ),
                    ],
                ),
            ],
        )
        edit_view = ft.Row(
            visible=False,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                edit_name,
                ft.IconButton(
                    icon=ft.Icons.DONE_OUTLINE_OUTLINED,
                    icon_color=ft.Colors.GREEN,
                    tooltip="Update To-Do",
                    on_click=save_clicked,
                ),
            ],
        )
        task_control.controls = [display_view, edit_view]
        task_states.append(state)
        return task_control

    def add_clicked(e) -> None:
        if new_task.value:
            tasks.controls.append(create_task(new_task.value))
            new_task.value = ""
            update_ui()

    def clear_clicked(e) -> None:
        for state in task_states[:]:
            if state["completed"]:
                tasks.controls.remove(state["control"])
                task_states.remove(state)
        update_ui()

    def filter_changed(e) -> None:
        update_ui()

    new_task = ft.TextField(
        key="new_task",
        hint_text="What needs to be done?",
        on_submit=add_clicked,
        expand=True,
    )
    filter_bar = ft.TabBar(
        scrollable=False,
        tabs=[ft.Tab(label=label) for label in tab_labels],
    )
    filter_tabs = ft.Tabs(
        length=len(tab_labels),
        selected_index=0,
        on_change=filter_changed,
        content=filter_bar,
    )

    return ft.SafeArea(
        content=ft.Column(
            width=600,
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(
                            value="Todos",
                            theme_style=ft.TextThemeStyle.HEADLINE_MEDIUM,
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Row(
                    controls=[
                        new_task,
                        ft.FloatingActionButton(
                            key="add_task",
                            icon=ft.Icons.ADD,
                            on_click=add_clicked,
                        ),
                    ],
                ),
                ft.Column(
                    spacing=25,
                    controls=[
                        filter_tabs,
                        tasks,
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                items_left,
                                ft.Button(
                                    content="Clear completed",
                                    on_click=clear_clicked,
                                ),
                            ],
                        ),
                    ],
                ),
            ],
        )
    )




def main(page: ft.Page):
    page.add(build_todo(page))


if __name__ == "__main__":
    ft.run(main)

import functions
import FreeSimpleGUI as sg

label = sg.Text("Enter a task:")
input_box = sg.InputText(tooltip="Enter a task", key="task")
add_button = sg.Button("Add Task", size=(10, 1), key="add")
list_box = sg.Listbox(values=functions.get_tasks(), key="tasks", enable_events=True, size=(45, 10))
edit_button = sg.Button("Edit Task", size=(10, 1), key="edit")
complete_button = sg.Button("Complete Task", size=(10, 1), key="complete")
exit_button = sg.Button("Exit", size=(10, 1), key="exit")

window = sg.Window("My Todo App", size=(500, 400), 
                   layout=[[label], 
                           [input_box, add_button], 
                           [list_box, edit_button, complete_button], 
                           [exit_button]])
window.read()
window.close()

import tkinter as tk
from tkinter import messagebox, font

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple To-Do List")
        self.root.geometry("400x500")
        self.root.resizable(True, True)
        
        self.root.configure(bg="#f0f0f0")
        
        title_label = tk.Label(root, text="My To-Do List", 
                              font=("Arial", 16, "bold"), 
                              bg="#f0f0f0", fg="#333")
        title_label.pack(pady=10)
        
        input_frame = tk.Frame(root, bg="#f0f0f0")
        input_frame.pack(pady=5, padx=20, fill="x")
        
        self.task_entry = tk.Entry(input_frame, font=("Arial", 12), width=25)
        self.task_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
        self.task_entry.bind("<Return>", self.add_task)
        
        add_btn = tk.Button(input_frame, text="Add Task", 
                           command=self.add_task, 
                           bg="#4CAF50", fg="white", 
                           font=("Arial", 10, "bold"),
                           cursor="hand2")
        add_btn.pack(side="right")
        
        list_frame = tk.Frame(root, bg="#f0f0f0")
        list_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.task_listbox = tk.Listbox(list_frame, 
                                      yscrollcommand=scrollbar.set,
                                      font=("Arial", 11),
                                      selectmode="single",
                                      height=15,
                                      bg="white",
                                      selectbackground="#5eb6f5")
        self.task_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        
        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack(pady=10, padx=20, fill="x")
        
        complete_btn = tk.Button(btn_frame, text="Mark Complete", 
                                command=self.complete_task,
                                bg="#2196F3", fg="white",
                                font=("Arial", 10, "bold"),
                                cursor="hand2")
        complete_btn.pack(side="left", padx=(0, 5))
        
        delete_btn = tk.Button(btn_frame, text="Delete Task", 
                              command=self.delete_task,
                              bg="#f44336", fg="white",
                              font=("Arial", 10, "bold"),
                              cursor="hand2")
        delete_btn.pack(side="left", padx=5)

        clear_btn = tk.Button(btn_frame, text="Clear All", 
                             command=self.clear_all,
                             bg="#FF9800", fg="white",
                             font=("Arial", 10, "bold"),
                             cursor="hand2")
        clear_btn.pack(side="right")
        
        self.status_label = tk.Label(root, text="Ready", 
                                    bg="#f0f0f0", fg="#666",
                                    font=("Arial", 9))
        self.status_label.pack(side="bottom", pady=5)
        
        self.task_entry.focus()
        
    def add_task(self, event=None):
        task = self.task_entry.get().strip()
        if task:
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
            self.status_label.config(text=f"Task added: '{task}'")
        else:
            messagebox.showwarning("Warning", "Please enter a task!")
            
    def complete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            task = self.task_listbox.get(selected_index)
            
            if not task.startswith(":D "):
                completed_task = ":D " + task
                self.task_listbox.delete(selected_index)
                self.task_listbox.insert(selected_index, completed_task)
                self.task_listbox.selection_set(selected_index)
                self.status_label.config(text="Task marked as complete!")
            else:
                self.status_label.config(text="Task already completed!")
                
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to complete!")
            
    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            task = self.task_listbox.get(selected_index)
            self.task_listbox.delete(selected_index)
            self.status_label.config(text=f"Deleted: '{task}'")
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete!")
            
    def clear_all(self):
        if self.task_listbox.size() > 0:
            if messagebox.askyesno("Confirm", "Are you sure you want to clear all tasks?"):
                self.task_listbox.delete(0, tk.END)
                self.status_label.config(text="All tasks cleared!")
        else:
            messagebox.showinfo("Info", "No tasks to clear!")

def main():
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
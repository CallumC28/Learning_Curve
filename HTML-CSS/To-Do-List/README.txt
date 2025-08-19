# To-Do List Application

## Overview

This is a simple To-Do List Application built using HTML, CSS, and JavaScript. The application allows users to add new tasks, mark tasks as completed, delete tasks, and filter tasks based on their status (All, Completed, Pending).

## Features

1. **Add New Tasks**: Users can add new tasks to the list by typing in the input field and clicking the "Add Task" button.
2. **Mark Tasks as Complete**: Users can mark tasks as completed by clicking the checkmark button next to each task.
3. **Delete Tasks**: Users can delete tasks by clicking the delete button (red cross) next to each task.
4. **Filter Tasks**: Users can filter tasks to show all tasks, only completed tasks, or only pending tasks.

## How It Works

- **Adding Tasks**: When a new task is added via the input field and "Add Task" button, it is stored in a JavaScript array and rendered in the list.
- **Toggling Completion**: Clicking the checkmark button toggles the `completed` status of the task. Completed tasks are displayed with a line-through style.
- **Deleting Tasks**: Clicking the delete button removes the task from the array and re-renders the list.
- **Filtering Tasks**: Clicking the filter buttons changes the view to display all tasks, only completed tasks, or only pending tasks.

## Coding Techniques

### HTML

- Basic HTML structure with a form for task input, buttons for filtering, and an unordered list to display tasks.
- Semantic HTML elements to enhance readability and accessibility.

### CSS

- **Styling**: CSS is used to style the application, including the layout, buttons, and task list items.
- **Responsive Design**: The application is styled to be responsive and look good on different screen sizes.

### JavaScript

- **DOM Manipulation**: JavaScript is used to manipulate the DOM to add, remove, and update tasks in the list.
- **Event Handling**: Event listeners are added to handle user interactions, such as adding tasks, toggling task completion, deleting tasks, and filtering tasks.
- **Data Management**: Tasks are stored in an array, and the array is updated and rendered whenever a task is added, completed, or deleted.
- **Filtering**: The application uses JavaScript filtering techniques to display tasks based on their status.

## File Structure

- `index.html`: The main HTML file that contains the structure of the application.

## How to Run

1. Save the code in a file named `index.html`.
2. Open the `index.html` file in a web browser.

The application should now be running and ready for use. You can start adding, completing, deleting, and filtering tasks.

## Conclusion

This To-Do List Application demonstrates the use of HTML, CSS, and JavaScript to create a functional and interactive web application. It showcases basic DOM manipulation, event handling, and data management techniques that are fundamental to web development.

// Головний компонент. Збирає докупи форму додавання і список завдань.
import TaskForm from './components/TaskForm.jsx'
import TaskList from './components/TaskList.jsx'

export default function App() {
  return (
    <main>
      <h1>Планувальник навантаження</h1>
      {/* TODO (крок 10): <TaskForm onCreated={...} /> */}
      <TaskForm />
      {/* TODO (крок 9): показати завдання з бекенда */}
      <TaskList />
    </main>
  )
}

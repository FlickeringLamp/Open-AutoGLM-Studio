import './App.css';
import ChatPanel from './components/ChatPanel';
import SettingsBar from './components/SettingsBar';

function App() {
  return (
    <div className="App">
      <div className="main-page">
        <SettingsBar />
        <ChatPanel/>
      </div>
    </div>
  );
}

export default App;

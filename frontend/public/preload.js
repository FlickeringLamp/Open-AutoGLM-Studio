const { contextBridge, ipcRenderer } = require('electron');

// 在这里可以暴露一些安全的API给渲染进程
contextBridge.exposeInMainWorld('electronAPI', {
  // 示例：可以在这里添加一些 Electron 特定的功能
  getVersion: () => process.versions.electron,
  
  // 如果需要与主进程通信，可以在这里添加
  // sendMessage: (message) => ipcRenderer.invoke('some-channel', message)
});

// 设置媒体自动播放策略
window.addEventListener('DOMContentLoaded', () => {
  // 在 Electron 中，我们可以覆盖默认的自动播放策略
  const videos = document.querySelectorAll('video');
  const audios = document.querySelectorAll('audio');
  
  videos.forEach(video => {
    video.setAttribute('autoplay', '');
  });
  
  audios.forEach(audio => {
    audio.setAttribute('autoplay', '');
  });
});

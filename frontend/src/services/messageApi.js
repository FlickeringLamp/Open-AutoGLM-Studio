import api from "./api.js";

// 发送消息到后端
const sendMessage = async function*(message){
  try {
    // 使用 api.post 方法获取响应
    const response = await api.post('/api/chat/message', { user_input: message });
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    // 获取响应的ReadableStream
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    
    while(true) {
      const { done, value } = await reader.read();
      if (done) break;
      
      // 解码并yield每个数据块
      const chunk = decoder.decode(value, { stream: true });
      yield chunk;
    }
  } catch(error) {
    console.log(error);
    throw error;
  }
}

export default sendMessage;
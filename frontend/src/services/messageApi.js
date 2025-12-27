import api from "./api";
import removeInterrupt from "./interruptApi.js";

// 发送消息到后端
const sendMessage = async (message) => {
  try {
    const response = await api.post('/api/chat/message', {user_input : message}, {
      responseType: 'text'  // 设置响应类型为文本
    });
    let fullResponse = '';
    let hasInterrupt = false;
    
    // 处理流式响应
    const responseText = response.data;
    
    // 查找JSON中断消息的位置
    const jsonStartIndex = responseText.indexOf('{"type": "interrupt"');
    
    if (jsonStartIndex !== -1) {
      // 提取JSON部分
      const jsonEndIndex = responseText.indexOf('}', jsonStartIndex) + 1;
      const jsonString = responseText.substring(jsonStartIndex, jsonEndIndex);
      
      try {
        const interruptData = JSON.parse(jsonString);
        if (interruptData.type === 'interrupt') {
          hasInterrupt = true;
          const textBeforeInterrupt = responseText.substring(0, jsonStartIndex);
          console.log('中断消息前的文本内容:', textBeforeInterrupt);
          console.log('检测到中断消息:', interruptData);
        }
      } catch (e) {
        console.error('解析中断消息失败:', e);
      }
      
      // 提取文本部分（JSON之前的内容）
      fullResponse = responseText.substring(0, jsonStartIndex);
    } else {
      // 如果没有中断消息，整个响应都是文本
      fullResponse = responseText;
    }    
    // 如果有中断消息，自动调用removeInterrupt
    if (hasInterrupt) {
      console.log('自动解除中断...');
      const interruptResponse = await removeInterrupt();
      // 使用interruptApi返回的数据作为响应内容
      if (interruptResponse && interruptResponse.data) {
        fullResponse = interruptResponse.data;
      }
    }
    
    return { content: fullResponse, hasInterrupt };
  }catch(error){
    console.log(error);
    throw error;
  }
}

export default sendMessage
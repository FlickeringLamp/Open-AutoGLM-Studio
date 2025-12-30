import api from "./api.js"

// 处理中断
const removeInterrupt = async() =>{
  try{
    const response = await api.post('/api/chat/state/interrupt');
    console.log(response);
    return response;
  }catch(error){
    console.log(error);
    throw error;
  }
}

export default removeInterrupt
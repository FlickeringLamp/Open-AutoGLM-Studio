import api from "./api.js"

// 处理中断
const removeInterrupt = async() =>{
  try{
    const remove_interrupt = await api.post('/api/chat/state/interrupt');
    console.log(remove_interrupt);
    return remove_interrupt;
  }catch(error){
    console.log(error);
    throw error;
  }
}

export default removeInterrupt
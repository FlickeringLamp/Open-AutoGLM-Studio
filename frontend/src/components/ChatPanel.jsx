// 提供一个聊天交互的基本面板
import "./ChatPanel.css";
import { useState,useEffect,useRef } from 'react';
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome';
import { faPaperPlane } from '@fortawesome/free-solid-svg-icons';
import sendMessage from '../services/messageApi.js';
import removeInterrupt from '../services/interruptApi.js'

const ChatPanel = ()=>{
    const formRef = useRef(null);
    
    const handleSubmit = async (e) => {
        e.preventDefault();
        const formData = new FormData(formRef.current);
        const message = formData.get('ai-chat');
        
        if (!message || message.trim() === '') {
            return;
        }
        
        try{
            formRef.current.reset();
            const result = await sendMessage(message);
            // 处理响应内容
            if (result && result.content) {
                // 显示AI响应内容
                console.log("AI响应:", result.content);
            }
            
            // 如果有中断信息，messageApi.js已经自动处理了
            if (result && result.hasInterrupt) {
                console.log("已检测并处理中断");
            }
            
            return result;
        }catch(error){
            console.error("发送失败：",error);
        }
    };

    return (
        <div className='chatpanel'>
            <div className='display-case'>
            </div>
            <form ref={formRef} onSubmit={handleSubmit}>
                <textarea
                    name='ai-chat'
                    className='chat-input'
                    placeholder='请输入消息...'
                    rows={4}
                />
                <button
                    type="submit"
                    className="send-button"
                >
                    <FontAwesomeIcon icon={faPaperPlane} />
                </button>
            </form>
        </div>
    );
}

export default ChatPanel
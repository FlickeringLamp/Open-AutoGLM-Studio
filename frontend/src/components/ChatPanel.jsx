// 提供一个聊天交互的基本面板
import "./ChatPanel.css";
import { useState,useEffect,useRef } from 'react';
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome';
import { faPaperPlane } from '@fortawesome/free-solid-svg-icons';
import sendMessage from '../services/messageApi.js';

const ChatPanel = ()=>{
    const formRef = useRef(null);
    const [messages, setMessages] = useState([])
    const [isStreaming, setIsStreaming] = useState(false)
    
    const handleSubmit = async (e) => {
        e.preventDefault();
        const formData = new FormData(formRef.current);
        const userMessage = formData.get('user-input');
        
        if (!userMessage || userMessage.trim() === '') {
            return;
        }
        
        try{
            formRef.current.reset();
            setMessages(prev =>[...prev,{type:"user",content:userMessage}]);
            setMessages(prev =>[...prev,{type:"ai",content:""}]);
            setIsStreaming(true);
            const result = sendMessage(userMessage)
            let newAiResponse = "";
            for await (const chunk of result){
                newAiResponse += chunk
                setMessages(prev=>{
                    const newMessages = [...prev];
                    if (newMessages[newMessages.length-1].type === "ai"){
                        newMessages[newMessages.length - 1] = {
                            ...newMessages[newMessages.length-1],
                            content: newAiResponse
                        };
                    }
                    return newMessages;
                });
            }
        }catch(error){
            console.error("发送失败：",error);
        }
    };

    return (
        <div className='chatpanel'>
            <div className='display-case'>
                {messages.map((message,index)=>(
                    <div
                    key={index}
                    className="message"
                    >
                        {message.content}
                    </div>
                ))}
            </div>
            <form ref={formRef} onSubmit={handleSubmit}>
                <textarea
                    name='user-input'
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
import os
from dotenv import load_dotenv
from zhipuai import ZhipuAI, APIConnectionError
load_dotenv()
client=ZhipuAI(api_key=os.getenv("zhipu_key"))

def chat_with_ai():
    messages=[{"role":"system","content":"你是一个专业、简洁、友好的AI助手，回答清晰准确，不啰嗦。"}]
    print("=" * 50)
    print("🤖 LLM智能对话助手（输入【退出】结束对话）")
    print("=" * 50)
    while True:
        user_input=input("你：").strip()
        if user_input.lower() in ["退出","exit","quit"]:
            print("\n👋 对话已结束")
            break
        if not user_input:
            print("⚠️  输入内容不能为空，请重新输入！")
            continue
        messages.append({"role":"user","content":user_input})
        if len(messages)>8:
            messages=[messages[0]]+messages[-7:]
        try:
            r=client.chat.completions.create(
                model="glm-4-flash",
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            reply=r.choices[0].message.content
            print("AI 回复：",reply)
            messages.append({"role":"assistant","content":reply})
        except APIConnectionError:
            print("❌ 网络链接失败，请重新联网或稍后重试！")
            messages.pop()
        except Exception as e:
            print("❌ 出错啦：",str(e))
            messages.pop()

if __name__=="__main__":
    chat_with_ai()

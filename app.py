from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import random

app = FastAPI()

HTML = """<!DOCTYPE html><html dir=rtl><head><meta charset=UTF-8>
<meta name=viewport content="width=device-width,initial-scale=1.0">
<title>ConsciousStream</title>
<style>
body{font-family:sans-serif;background:#0f1117;color:#e8eaed;text-align:center;padding:20px}
h1{color:#6366f1}
.box{background:#1a1d27;border-radius:12px;padding:16px;margin:12px auto;max-width:400px;text-align:left}
.ok{color:#10b981}
a{color:#818cf8}
</style></head><body>
<h1>🧠 ConsciousStream</h1>
<p class=ok>✅ الخادم يعمل بنجاح!</p>
<div class=box><h3>📡 API:</h3><p>POST <b>/chat</b></p>
<p>Body: {"message":"مرحبا"}</p></div>
<p><a href=/docs>📋 التوثيق</a></p>
</body></html>"""

memory = {}

@app.get("/")
def home():
    return HTMLResponse(content=HTML)

@app.post("/chat")
async def chat(data: dict):
    msg = data.get("message", "")
    task = data.get("task_id", "default")
    
    if task not in memory:
        memory[task] = []
    
    memory[task].append(msg)
    
    m = msg.lower()
    
    if any(w in m for w in ["مرحبا","هلا","السلام"]):
        reply = "👋 وعليكم السلام! أنا ConsciousStream. كيف أقدر أساعدك؟"
    elif any(w in m for w in ["شكرا","تسلم"]):
        reply = "🙏 العفو! تحت أمرك."
    elif any(w in m for w in ["اسمك","من انت"]):
        reply = "🧠 أنا ConsciousStream - نظام ذكي للتيار الواعي المستمر. عندي ذاكرة لكل مهمة وقدرة على إدارة مهام متعددة."
    elif any(w in m for w in ["قدراتك","تستطيع"]):
        reply = "📋 أقدر على:\n✅ إدارة مهام متعددة\n✅ ذاكرة منفصلة لكل مهمة\n✅ تذكّر السياق\n✅ استرجاع المحادثات"
    elif any(w in m for w in ["قصة","رواية","اكتب"]):
        reply = "📖 فكرة رائعة! خلينا نبني القصة مع بعض. اختر النوع:\n1️⃣ خيال علمي\n2️⃣ غموض\n3️⃣ رومانسي\n4️⃣ تاريخي"
    elif any(w in m for w in ["فكرة","اقترح"]):
        reply = "💡 عندي اقتراح! في مهمة '" + task + "'، نقدر:\n• نحدد الهدف\n• نقسم الشغل\n• ننفذ خطوة خطوة\n\nرأيك؟"
    elif len(m) > 50:
        reply = "📝 رسالة مفصلة! خليني أراجعها وأعطيك ردي. هل في نقطة معينة تركز عليها؟"
    else:
        replies = [
            "👌 تمام. خلينا نتعمق أكثر. إيش الخطوة الجاية؟",
            "🤔 نقطة مهمة. تقدر توضح أكثر؟",
            "📋 تم التسجيل. هذا يفتح أفكار جديدة.",
            "💭 فاهم عليك. عندي أفكار ممكن تفيدنا.",
            "✨ ممتاز! نبني على هالكلام."
        ]
        reply = random.choice(replies)
    
    memory[task].append(reply)
    
    return {
        "response": reply,
        "task_id": task,
        "messages": len(memory[task])
    }

@app.get("/stats")
def stats():
    return {"tasks": len(memory), "status": "online"}

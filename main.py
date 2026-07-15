import os #osの操作（フォルダの操作などが可能に）
from fastapi import FastAPI
from dotenv import load_dotenv
from pydantic import BaseModel ,Field  # バリデーション（型チェック）、型アノテーション（型ヒント）を可能に
from google import genai

load_dotenv()   # .envの環境変数を書き込み
app = FastAPI()#アプリケーションインスタンス作成

# あくまでただの型
class RoadmapRequest(BaseModel):
    keyword:str

class RoadmapResponse(BaseModel):
    # キー：値＝Field(description="プロンプト")
    title:str=Field(description="タイトル")
    order:int=Field(description="順番")
    reason:str=Field(description="理由")
    learning_time:int=Field(description="所要時間")   



# 生成AIの設定
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-flash-latest"
config = {
    # JSON形式で返すことを指定
     "response_mime_type": "application/json",
    # リスト形式でJSONの（キー：値）を指定
    "response_schema": list[RoadmapResponse] 
}


@app.post("/roadmap")
def AIanswer(req:RoadmapRequest)->list[RoadmapResponse]:

    prompt = f"「{req.keyword}」を初心者が学ぶ学習ロードマップを、前提となる基礎から応用へ正しい順番で作ってください。各ステップに、その順番である理由と目安の所要時間も付けてください。"
    # プログラム上ではまだ文字列としてしか認識できない
    response = client.models.generate_content(model=MODEL, contents=prompt,config=config)
    #JSONにパース（SDK？）
    roadmap = response.parsed
    return roadmap
  


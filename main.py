import os #osの操作（フォルダの操作などが可能に）
from fastapi import FastAPI
from dotenv import load_dotenv
from pydantic import BaseModel ,Field  # バリデーション（型チェック）、型アノテーション（型ヒント）を可能に
from google import genai
from sqlalchemy import create_engine,Column, String ,Integer,ForeignKey# pythonのORM
from sqlalchemy.orm import declarative_base ,sessionmaker
from fastapi.responses import HTMLResponse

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

# ORMの基底クラス作成
Base = declarative_base()

# RDBと対応するクラスを作成
class Keyword(Base):
    __tablename__='keywords'
    id = Column(Integer, primary_key=True)
    keyword=Column(String)

class Roadmap(Base):
    __tablename__ = 'roadmaps'
    id = Column(Integer, primary_key=True)
    keyword_id=Column(Integer, ForeignKey("keywords.id"))
    title= Column(String)
    order = Column(Integer)
    reason = Column(String)
    learning_time = Column(Integer)


DATABASE_URL=os.environ["DATABASE_URL"]
# エンジン作成（DBへの接続を確立）
engine = create_engine(DATABASE_URL, echo=False)

# セッション作成（データベースのSQLの作成、コミット）
Session = sessionmaker(bind=engine)
session = Session()

# Baseを基底クラスとしたクラスを全てテーブルとして作成
Base.metadata.create_all(engine)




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
    # 一度検索したものをDBで探す
    existing=session.query(Keyword).filter(Keyword.keyword==req.keyword).first()
    if existing:
        return session.query(Roadmap).filter(Roadmap.keyword_id==existing.id).all()
    
    # ORMクラスの型じゃないとセッションで入れれない
    kw = Keyword(keyword=req.keyword)
    session.add(kw)
    session.commit()
    prompt = f"「{req.keyword}」を初心者が学ぶ学習ロードマップを、前提となる基礎から応用へ正しい順番で作ってください。各ステップに、その順番である理由と目安の所要時間も付けてください。"
    
    # プログラム上ではまだ文字列としてしか認識できない
    response = client.models.generate_content(model=MODEL, contents=prompt,config=config)

    #JSONにパース（SDK？）
    roadmaps = response.parsed

    rows = [Roadmap(keyword_id=kw.id,title=s.title,order=s.order,reason=s.reason,learning_time=s.learning_time)
            for s in roadmaps]
    session.add_all(rows)
    session.commit()
    
    return roadmaps


@app.get("/keywords")
def list_keywords():
    return session.query(Keyword).all()

@app.get("/roadmaps")
def list_roadmaps():
    return session.query(Roadmap).all()

# パスパラメータで絞り込み
@app.get("/roadmaps/search/{keyword_id}")
def keywordsearch(keyword_id:int):
    return session.query(Roadmap).filter(Roadmap.keyword_id ==keyword_id).all()

@app.get("/", response_class=HTMLResponse)
def home():
    with open("static/index.html", encoding="utf-8") as f:
        return f.read()
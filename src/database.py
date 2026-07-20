import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

embedding_function = SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "chroma_db")

client = chromadb.PersistentClient(path=DB_PATH)

# client = chromadb.PersistentClient(path="chroma_db")

try:
    client.delete_collection("sports")
except:
    pass

collection = client.create_collection(
    name="sports",
    embedding_function=embedding_function
)

sports_facts = [

# ---------------- Cricket ----------------

"India won the ICC Men's Cricket World Cup in 1983 under Kapil Dev.",
"India won the ICC Men's Cricket World Cup again in 2011 under MS Dhoni.",
"Australia has won the ICC Cricket World Cup six times.",
"Virat Kohli is known as the King of Cricket.",
"Sachin Tendulkar scored 100 international centuries.",
"Rohit Sharma has scored multiple ODI double centuries.",
"The Ashes is played between England and Australia.",
"The ICC Champions Trophy returned in 2025.",
"Jasprit Bumrah is India's premier fast bowler.",
"MS Dhoni is famous for the helicopter shot.",

# ---------------- Football ----------------

"Lionel Messi won the FIFA World Cup in 2022.",
"Argentina won the FIFA World Cup 2022.",
"Cristiano Ronaldo has won five Ballon d'Or awards.",
"Real Madrid has won the most UEFA Champions League titles.",
"The FIFA World Cup is held every four years.",
"Kylian Mbappe won the FIFA World Cup in 2018.",
"Neymar is Brazil's all-time leading scorer.",
"Manchester City won the UEFA Champions League in 2023.",
"Barcelona's home stadium is Camp Nou.",
"Erling Haaland plays as a striker.",

# ---------------- Tennis ----------------

"Novak Djokovic has won multiple Grand Slam titles.",
"Wimbledon is the oldest tennis tournament.",
"Rafael Nadal is known as the King of Clay.",
"Roger Federer won 20 Grand Slam titles.",
"Serena Williams has won 23 Grand Slam singles titles.",
"The Australian Open is played on hard courts.",
"The French Open is played on clay.",
"US Open is played on hard courts.",
"Carlos Alcaraz won Wimbledon 2023.",
"Iga Swiatek is one of the world's top women's tennis players.",

# ---------------- Basketball ----------------

"Michael Jordan won six NBA championships.",
"LeBron James became the NBA's all-time leading scorer.",
"Stephen Curry revolutionized the three-point shot.",
"The NBA was founded in 1946.",
"The Boston Celtics have won the most NBA championships.",
"Los Angeles Lakers are one of the most successful NBA teams.",
"Giannis Antetokounmpo plays for the Milwaukee Bucks.",
"Nikola Jokic won multiple NBA MVP awards.",
"Basketball teams have five players on the court.",
"The NBA Finals determine the league champion.",

# ---------------- Badminton ----------------

"India won the Thomas Cup in 2022.",
"P. V. Sindhu won India's first Olympic silver medal in badminton.",
"Saina Nehwal won India's first Olympic badminton bronze medal.",
"China has won the most Thomas Cup titles.",
"The BWF organizes international badminton tournaments.",
"Badminton was introduced in the Olympics in 1992.",
"PV Sindhu won the BWF World Championship in 2019.",
"Kidambi Srikanth won multiple BWF titles.",
"Indonesia has a rich badminton history.",
"Malaysia has produced many legendary badminton players."

]

ids = [str(i) for i in range(len(sports_facts))]

collection.add(
    documents=sports_facts,
    ids=ids
)

print("=" * 60)
print("Sports Knowledge Base Created Successfully")
print(f"Loaded {len(sports_facts)} facts.")
print("=" * 60)
from groq import Groq
import os
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError
import json

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

client = Groq(api_key=api_key)

class Article(BaseModel):
    title: str
    content: str

def extract_article(user_input: str):
    system_prompt = (
        "Tu es un assistant qui extrait le titre et le contenu d'un article"
        " à partir d'un texte donné. Retourne les information au format json."
        "title + content. Ne retourne que le json."
    )
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )
    text = response.choices[0].message.content
    print("\nRéponse brut de Groq:\n", text)

    try:
        article_data = json.loads(text)
        article = Article.model_validate(article_data)
        print("\nArticle extrait: \n")
        print(json.dumps(article.model_dump(), indent=2, ensure_ascii=False))
    except (json.JSONDecodeError, ValidationError) as e:
        print("\nErreur de validation des données:\n", e)

if __name__ == "__main__":
    sample_input = """Une équipe de chercheurs de l'université de Tokyo a dévoilé un robot humanoïde capable d'apprendre de nouvelles tâches simplement en observant des vidéos.
    Le projet, publié le 12 janvier 2025 dans la revue TechScience, démontre que le robot peut reproduire avec précision des gestes complexes après seulement quelques minutes d'analyse.
    Cette avancée pourrait accélérer l'intégration des robots dans le domaine médical, industriel et domestique.
    """
    extract_article(sample_input)
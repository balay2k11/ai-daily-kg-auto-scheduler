from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv()

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(os.getenv("NEO4J_USER"), os.getenv("NEO4J_PASSWORD"))
)

def create_news_node(title, source, url):
    with driver.session() as session:
        session.run(
            """
            MERGE (n:News {title: $title})
            SET n.url = $url
            MERGE (s:Source {name: $source})
            MERGE (n)-[:PUBLISHED_BY]->(s)
            """,
            title=title,
            source=source,
            url=url
        )

def get_all_news():
    with driver.session() as session:
        result = session.run(
            """
            MATCH (n:News)-[:PUBLISHED_BY]->(s:Source)
            RETURN n.title AS title, n.url AS url, s.name AS source
            ORDER BY n.title DESC
            """)
        return [record.data() for record in result]

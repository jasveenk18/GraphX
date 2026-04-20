from graph.neo4j_connection import Neo4jConnection
from llm.embeddings import get_embedding
from llm.ollama_llm import extract_entities
from utils.helpers import safe_json_parse
from concurrent.futures import ThreadPoolExecutor

class GraphBuilder:
    def __init__(self):
        self.db = Neo4jConnection()

    def create_chunk(self, text):
        embedding = get_embedding(text)

        query = """
        CREATE (c:Chunk {text: $text, embedding: $embedding})
        RETURN id(c) as id
        """

        result = self.db.run_query(query, {
            "text": text,
            "embedding": embedding
        })

        return result[0]["id"]

    def create_entity(self, name, type_):
        query = """
        MERGE (e:Entity {name: $name})
        SET e.type = $type
        """

        self.db.run_query(query, {
            "name": name,
            "type": type_
        })

    def link_chunk_entity(self, chunk_id, entity_name):
        query = """
        MATCH (c) WHERE id(c) = $cid
        MATCH (e:Entity {name: $name})
        MERGE (c)-[:MENTIONS]->(e)
        """

        self.db.run_query(query, {
            "cid": chunk_id,
            "name": entity_name
        })

    def create_relationship(self, source, target, relation):
        relation_type = relation.upper().replace(" ", "_")

        query = f"""
        MATCH (a:Entity {{name: $source}})
        MATCH (b:Entity {{name: $target}})
        MERGE (a)-[r:{relation_type}]->(b)
        """

        self.db.run_query(query, {
        "source": source,
        "target": target
    })

    def process_chunk(self, chunk):
        chunk_id = self.create_chunk(chunk)

        raw = extract_entities(chunk)
        data = safe_json_parse(raw)

        entities = data.get("entities", [])
        relations = data.get("relationships", [])

        for ent in entities:
            self.create_entity(ent["name"], ent.get("type", "Unknown"))
            self.link_chunk_entity(chunk_id, ent["name"])

        for rel in relations:
            source = rel.get("source")
            target = rel.get("target")

            if not source or not target:
              continue

        self.create_relationship(
            source,
            target,
            rel.get("relation", "related")
        )


    def build_graph(self, chunks):
        with ThreadPoolExecutor(max_workers=4) as executor:
            executor.map(self.process_chunk, chunks)
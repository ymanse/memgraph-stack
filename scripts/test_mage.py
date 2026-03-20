"""
Memgraph MAGE 알고리즘 테스트 스크립트
"""
from neo4j import GraphDatabase

def test_mage():
    driver = GraphDatabase.driver("bolt://localhost:7687")
    
    try:
        with driver.session() as session:
            print("🔗 Memgraph 연결 성공!\n")
            
            # 1. 테스트 데이터 생성
            print("1️⃣ 샘플 그래프 생성 중...")
            session.run("""
                MATCH (n) DETACH DELETE n;
                CREATE (a:Person {name: 'Alice'}),
                       (b:Person {name: 'Bob'}),
                       (c:Person {name: 'Charlie'}),
                       (d:Person {name: 'David'}),
                       (e:Person {name: 'Eve'})
                CREATE (a)-[:KNOWS]->(b),
                       (b)-[:KNOWS]->(c),
                       (c)-[:KNOWS]->(d),
                       (d)-[:KNOWS]->(a),
                       (a)-[:KNOWS]->(c),
                       (e)-[:KNOWS]->(a);
            """)
            print("   ✅ 5개 노드, 6개 관계 생성 완료\n")
            
            # 2. PageRank 실행
            print("2️⃣ PageRank 알고리즘 실행...")
            result = session.run("""
                CALL pagerank.get() 
                YIELD node, rank
                RETURN node.name as name, rank
                ORDER BY rank DESC;
            """)
            print("   결과:")
            for record in result:
                print(f"   - {record['name']}: {record['rank']:.4f}")
            print()
            
            # 3. Degree Centrality
            print("3️⃣ Degree Centrality 계산...")
            result = session.run("""
                CALL degree_centrality.get()
                YIELD node, degree
                RETURN node.name as name, degree
                ORDER BY degree DESC;
            """)
            print("   결과:")
            for record in result:
                print(f"   - {record['name']}: {record['degree']}")
            print()
            
            # 4. 사용 가능한 프로시저 확인
            print("4️⃣ 사용 가능한 MAGE 프로시저 (처음 10개)...")
            result = session.run("""
                CALL mg.procedures() YIELD name
                RETURN name
                ORDER BY name
                LIMIT 10;
            """)
            for record in result:
                print(f"   - {record['name']}")
            
            # 5. 정리
            session.run("MATCH (n) DETACH DELETE n;")
            print("\n✅ 테스트 데이터 정리 완료!")
            
    except Exception as e:
        print(f"\n❌ 오류 발생: {e}")
    finally:
        driver.close()
        print("\n🎉 테스트 완료!")

if __name__ == "__main__":
    print("=" * 50)
    print("Memgraph MAGE 알고리즘 테스트")
    print("=" * 50 + "\n")
    test_mage()

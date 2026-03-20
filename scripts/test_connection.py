"""
Memgraph 연결 테스트 스크립트
"""
from neo4j import GraphDatabase

def test_connection():
    # Memgraph에 연결
    driver = GraphDatabase.driver("bolt://localhost:7687")
    
    try:
        with driver.session() as session:
            # 데이터 생성
            session.run("CREATE (n:Test {name: 'Hello Memgraph', timestamp: datetime()}) RETURN n")
            print("✅ 노드 생성 성공!")
            
            # 데이터 조회
            result = session.run("MATCH (n:Test) RETURN n.name as name, n.timestamp as timestamp")
            for record in result:
                print(f"✅ 데이터 조회 성공: {record['name']} at {record['timestamp']}")
            
            # 데이터 삭제
            session.run("MATCH (n:Test) DELETE n")
            print("✅ 테스트 데이터 삭제 완료!")
            
    finally:
        driver.close()
        print("✅ 연결 종료")

if __name__ == "__main__":
    print("Memgraph 연결 테스트 시작...")
    try:
        test_connection()
        print("\n🎉 모든 테스트 통과!")
    except Exception as e:
        print(f"\n❌ 오류 발생: {e}")

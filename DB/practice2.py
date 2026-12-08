import streamlit as st
import sqlite3 as db
import pandas as pd

con = db.connect("library_join.db")
마우스 = con.cursor()

st.title("도서관 대여 관리")

# # DB에 존재하는 테이블 이름 확인
# 마우스.execute("SELECT name FROM sqlite_master WHERE type='table'")
# st.write(마우스.fetchall())

# # 테이블의 컬럼 및 자료형 확인
# 마우스.execute("PRAGMA table_info(members)")
# st.write(마우스.fetchall())

# # 테이블 전체 데이터 확인
# 마우스.execute("SELECT * FROM members")
# st.write(마우스.fetchall())

# # DataFrame 형태로 확인
# st.dataframe(pd.read_sql("SELECT * FROM members", con))
# st.dataframe(pd.read_sql("SELECT * FROM books", con))
# st.dataframe(pd.read_sql("SELECT * FROM loans", con))

# 회원번호 = 1

# 마우스.execute(
#     "SELECT loans.회원번호, books.도서명, loans.대여일 FROM loans JOIN books ON loans.도서번호 = books.도서번호 WHERE loans.회원번호 = ?",
#     (회원번호,)
# )

# 결과 = 마우스.fetchall()

# 표 = pd.DataFrame(결과, columns=["회원번호", "도서명", "대여일"])

# st.dataframe(표)

# 마우스.execute(
#     "SELECT members.이름, members.지역, loans.도서번호, loans.대여일 FROM members JOIN loans on members.회원번호 = loans.회원번호 WHERE 지역 = ?",
#     ("수원",)
# )

# 결과 = 마우스.fetchall()
# 표 = pd.DataFrame(결과, columns=["이름","지역", "도서번호", "대여일"])
# st.write(표)

# 마우스.execute(
#     "SELECT members.이름, books.도서명, books.장르, loans.대여일 FROM members JOIN loans ON members.회원번호 = loans.회원번호 JOIN books ON loans.도서번호 = books.도서번호 WHERE 이름 = ?",
#     ("철수",)
# )

# 결과 = 마우스.fetchall()
# 표 = pd.DataFrame(결과, columns = ["이름", "도서명", "장르", "대여일"])
# st.write(표)

# 마우스.execute("""
#     SELECT books.장르, COUNT(*) AS 대여횟수 
#     FROM loans 
#     JOIN books 
#     ON books.도서번호 = loans.도서번호
#     GROUP BY books.장르
#     ORDER BY 대여횟수 DESC
# """)

# 결과 = 마우스.fetchall()
# 표 = pd.DataFrame(결과, columns=["장르", "대여횟수"])
# st.write(표)

# 마우스.execute("""
#     SELECT members.회원번호 COUNTS(*) AS 대여횟수
#     FROM members
#     JOIN loans
#     ON members.회원번호 = loans.회원번호
#     GROUP BY members.회원번호
#     WHERE members.지역 = ?
# """, ("서울", ))

# 결과 = 마우스.fetchall()
# 표 = pd.DataFrame(결과, columns=["회원번호", "대여횟수"])
# st.write(표)

# 마우스.execute("""
#     SELECT members.이름, members.지역, COUNT(*) AS 대여횟수
#     FROM members
#     JOIN loans
#     ON members.회원번호 = loans.회원번호
#     GROUP BY members.회원번호
#     HAVING COUNT(*) >= ?
# """, (2,))

# 결과 = 마우스.fetchall()
# 표 = pd.DataFrame(결과, columns=["이름", "지역", "대여횟수"])
# st.write(표)

# 마우스.execute("""
#     SELECT members.지역, COUNT(*) AS 대여횟수
#     FROM members
#     JOIN loans
#     ON members.회원번호 = loans.회원번호
#     JOIN loans
#     ON books.도서번호 = loans.도서번호
#     WHERE books.장르 = ?
#     GROUP BY members.지역
#     HAVING COUNT(*) >= ?
#     ORDER BY COUNT(*) DESC
# """, ("IT", 2))

# 결과 = 마우스.fetchall()
# 표 = pd.DataFrame(결과, columns=["지역", "대여횟수"])

# 마우스.execute("""
#     SELECT 도서명, COUNT(DISTINCT loans.회원번호) AS 대여회원수
#     FROM books
#     JOIN loans
#     ON books.도서번호 = loans.도서번호
#     GROUP BY books.도서번호
#     HAVING COUNT(DISTINCT loans.회원번호) >= ?
# """,(2,))

# 결과 = 마우스.fetchall()
# 표 = pd.DataFrame(결과, columns=["도서명", "대여회원수"])
# st.write(표)

# 마우스.execute("""
#     SELECT members.이름, COUNT(members.회원번호) AS 대여횟수, COUNT(DISTINCT books.장르) AS 장르수
#     FROM members
#     JOIN loans
#     ON members.회원번호 = loans.회원번호
#     JOIN books
#     ON books.도서번호 = loans.도서번호
#     GROUP BY members.회원번호
#     HAVING COUNT(members.회원번호) >= ?
#     ORDER BY COUNT(DISTINCT books.장르) DESC
# """, (2,))

# 결과 = 마우스.fetchall()
# 표 = pd.DataFrame(결과, columns=["이름", "대여횟수", "장르수"])
# st.write(표)

# SQL 작성 순서
# SELECT 출력할 컬럼 지정
# FROM 기준 테이블 지정
# JOIN / ON 테이블 연결
# WHERE 행 조건
# GROUP BY 그룹화
# HAVING 그룹 필터링
# ORDER BY 결과 정렬


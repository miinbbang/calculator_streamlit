import streamlit as st #별칭,별명

st.header("간단한 계산기")

                  #아무것도 입력하지 않았을때, 초기값 0.0
num1 = st.number_input("첫 번째 숫자 입력: ", value = 0.0)
num2 = st.number_input("두 번째 숫자 입력: ", value = 0.0)

if st.button("더하기"):
    st.success(f"결과는 {num1+num2}")
if st.button("빼기"):
    st.success(f"결과는 {num1-num2}")
if st.button("곱하기"):
    st.success(f"결과는 {num1*num2}")
if st.button("나누기"):
    if num2 != 0:
        st.success(f"결과는 {num1/num2}")
    else:
        st.error("0으로 나눌 수 없습니다.")



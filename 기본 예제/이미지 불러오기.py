# 필요한 opencv 패키지를 임포트
import cv2

#첫번째 아규먼트로 지정한 파일을 컬러 포맷으로 불러움
#IMREAD_COLOR는 컬러 포맷으로 영상을 읽겟다 쉽게 말해, 컴퓨터에게 "이 이미지를 흑백이 아닌, 원래의 색상 그대로 가져와줘" 라고 말해주는 옵션
#이미지를 img_color변수에 넘파이 배열로 대입됨
img_color = cv2.imread("20240329_01110601000001_L01.jpg" , cv2.IMREAD_COLOR)


#이미지 파일이 없으면 img_color의 변수는 None 값없음이 된다
#이미지를 불러올수 없는 경우를 체크하기 위해 사용
if img_color is None:
    print("이미지 파일을 읽을수 없습니다")
    exit(1)

#이미지를 보여줄 윈도우를 생성합니다
#첫번째 아규먼트로 윈도우 식별자로 사용할 문자열을 지정
#지정한 문자열이 윈도우의 타이틀바에 보이게 된다
#창을 띄어주는데 그 창의 고유한 이름을 붙이는거인듯 여러개의 창을 띄울때 사용되는것같다
cv2.namedWindow("Color")



#윈도우 식별자가 "Color 인 윈도우에 변수 img_color가 가리키는 넘파이 배열에 저장되는 이미지를 보여줌"
#대부분의 경우 namewidows를 생략하고 imshow만 사용해도 윈도우에 이미지를 보여줌
cv2.imshow("Color", img_color)


#ms단위로 지정한 시간 만큼 대기
#0이면 opencv로 생성한 윈도우 창이 선택된 상태에서
#키보드 입력이 있을때 까지 대기
cv2.waitKey(0)

#사용이 끝난 윈도우 종료
cv2.destroyAllWindows()
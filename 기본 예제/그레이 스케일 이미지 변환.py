#참고로 그레이 스케일은 흑백을 의미

# 필요한 opencv 패키지를 임포트
import cv2

#첫번째 아규먼트로 지정한 파일을 컬러 포맷으로 불러움
#IMREAD_COLOR는 컬러 포맷으로 영상을 읽겟다 쉽게 말해, 컴퓨터에게 "이 이미지를 흑백이 아닌, 원래의 색상 그대로 가져와줘" 라고 말해주는 옵션
#이미지를 img_color변수에 넘파이 배열로 대입됨
img_color = cv2.imread("20240329_01110601000001_L01.jpg" , cv2.IMREAD_COLOR)

if img_color is None:
    print("이미지 파일을 읽을수 없습니다")
    exit(1)

#컬러 이미지를 먼저 보여주고
cv2.namedWindow("Color")
cv2.imshow("Color" , img_color )

#대기하다가 키보드 입력이 잇으면 다음줄 실행
cv2.waitKey(0)

#img_color에 저장된 컬러 이미지를 그레이 스케일 이미지로 변환 후 img_gray에 대입
#COLOR_BGR2GRAY는 bgr채널(이게 뭐지 rgb인가)을 가진 컬러 이미지를 그레일 스케일로 변환하겟다고 지정해주는것
img_gray = cv2.cvtColor(img_color , cv2.COLOR_BGR2GRAY)


#img_gray에 저장된 그레이 스케일 이미지 식별자가 Grayscale 인 창에 보여줌
#그레이 스케일 이미지가 컬러창에 보이게 된다
cv2.imshow("Grayscale" , img_gray)

#img_gray에 저장된 이미지를 첫번째 아규먼트로 지정한 파일로 저장
cv2.imwrite("grascale.jpg",img_gray)

#아무키나 누르면 프로그램 종료
cv2.waitKey(0)
cv2.destroyAllWindows()
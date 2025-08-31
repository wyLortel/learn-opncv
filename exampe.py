import cv2

# 이미지를 읽는 함수는 cv2.imread입니다.
img_color = cv2.imread("test.jpg", cv2.IMREAD_COLOR)

if img_color is None:
    print("이미지 파일을 읽을 수 없습니다.")
    exit(1)

# 윈도우 이름을 지정하는 함수는 cv2.namedWindow입니다.
cv2.namedWindow("color")
cv2.imshow("color", img_color)

# 키 입력을 기다리는 함수는 cv2.waitKey입니다.
cv2.waitKey(0)

# 모든 윈도우를 닫는 함수는 cv2.destroyAllWindows입니다.
cv2.destroyAllWindows()
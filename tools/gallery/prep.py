# 사용자 스크린샷 → 갤러리용 조각 (이름 흐리게 · BiS 탭 자르기)
from PIL import Image, ImageFilter
U = '/mnt/user-data/uploads/'
def blur(im, boxes, r=5):
    for b in boxes:
        reg = im.crop(b).filter(ImageFilter.GaussianBlur(r)); im.paste(reg, b[:2])
    return im
def go(src, out, crop=None, boxes=(), scale=2):
    im = Image.open(U + src).convert('RGB')
    im = blur(im, boxes)
    if crop: im = im.crop(crop)
    im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS); im.save(out)
go('b1569eea-image.png', 'roll.png')
go('6ff7a5db-image.png', 'board.png')
# 기록장: 르엘 던전 창 테두리 · 탭(내 BiS) 잘라 내고 이름 칸 흐리게
# (y, 오른쪽 끝): '내 nn' 이 붙은 줄은 숫자가 왼쪽으로 와서 더 짧게
R = {1: 366, 3: 366, 5: 366}
rows = [(322, 196 + 22 * k - 9, R.get(k, 399), 196 + 22 * k + 9) for k in range(11) if k != 4]  # 4번째 줄은 '모두 포기'
rows += [(310, 451, 359, 469), (322, 495, 366, 513)]
go('4b094990-image.png', 'log.png', crop=(8, 84, 447, 552), boxes=rows)
go('93510fae-image.png', 'menu.png', crop=(0, 20, 468, 470), boxes=[(240, 35, 300, 52), (180, 428, 208, 447), (0, 262, 48, 300)])
go('29b8f747-image.png', 'ask.png', boxes=[(94, 22, 115, 40)])
go('c19799aa-image.png', 'black.png', crop=(10, 0, 490, 480), boxes=[(30, 54, 80, 76), (48, 110, 82, 128)])
go('c4e021a0-image.png', 'alert.png', boxes=[(180, 114, 201, 133)])
go('d9c82cce-image.png', 'opts.png', crop=(8, 8, 474, 636))

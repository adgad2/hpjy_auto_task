import time
import pyautogui

from capture import grab_region
from detector import match_template
from alert import notify
from config import *

TARGET_TEMPLATE = "./templates/target.png"

full_screen = {
    "top": 0,
    "left": 0,
    "width": 2560,
    "height": 1440,
}


def buy(click_x, click_y):
    # 开始购买
    pyautogui.click(click_x, click_y)
    time.sleep(0.3)
    # 点击购买
    pyautogui.click(909, 1165)
    time.sleep(0.3)
    # 确认购买
    pyautogui.click(1630, 971)
    time.sleep(0.3)
    # 点击购买确认消息
    pyautogui.click(1270, 1264)
    time.sleep(0.3)


def fresh():
    pyautogui.click(2340, 139)
    time.sleep(0.3)


def confirm_buy():
    time.sleep(0.2)
    pyautogui.click(1621, 965)  # 点击购买
    time.sleep(0.2)
    pyautogui.press("space")  # 空格消除动画


def find_and_click(img_path):
    img = grab_region(full_screen)
    score, max_loc = match_template(img, img_path)
    if score >= MATCH_THRESHOLD:
        click_x = max_loc[0] + 2
        click_y = max_loc[1] + 2
        pyautogui.click(click_x, click_y)

    time.sleep(0.3)


def buy_coupon():
    i = 0
    while i < 35:
        img = grab_region(MARKET_REGION)
        score, max_loc = match_template(img, TARGET_TEMPLATE)
        if score >= MATCH_THRESHOLD:
            notify("发现目标商品!")
            click_x = (
                    MARKET_REGION["left"]
                    + max_loc[0]
                    + 10
            )
            click_y = (
                    MARKET_REGION["top"]
                    + max_loc[1]
                    + 10
            )
            buy(click_x, click_y)
        # 刷新
        fresh()
        time.sleep(SCAN_INTERVAL)
        i += 1


def woker():
    img = grab_region(full_screen)
    score, max_loc = match_template(img, "./templates/refuge.png")
    if score >= MATCH_THRESHOLD:
        # 进入到避难所
        click_x = max_loc[0] + 2
        click_y = max_loc[1] + 2
        pyautogui.click(click_x, click_y)
        # 点击工作台
        time.sleep(2)

    img = grab_region(full_screen)
    score, max_loc = match_template(img, "./templates/worker.png")
    if score >= MATCH_THRESHOLD:
        click_x = max_loc[0] + 2
        click_y = max_loc[1] + 2
        pyautogui.click(click_x, click_y)

    for i in range(2):
        img = grab_region(full_screen)
        score, max_loc = match_template(img, "./templates/worker_open.png")
        if score >= MATCH_THRESHOLD:
            click_x = max_loc[0] + 2
            click_y = max_loc[1] + 2
            pyautogui.click(click_x, click_y)
            # 点击动画并加回宝箱
            time.sleep(2)
            pyautogui.click(1242, 834)
            time.sleep(1)
            pyautogui.click(1287, 1265)
            time.sleep(1)
            find_and_click("./templates/add_worker.png")
            find_and_click("./templates/add_worker2.png")
            # 点击动画并加回宝箱
            time.sleep(0.5)

    # 购买加速券
    find_and_click("./templates/add_button.png")
    find_and_click("./templates/common_buy_button.png")
    for i in range(3):
        time.sleep(0.1)
        pyautogui.click(1428, 850)
    confirm_buy()

    # 购买工作台宝箱
    find_and_click("./templates/worker_box.png")
    find_and_click("./templates/common_buy_button.png")
    # 增加数量
    for i in range(2):
        time.sleep(0.1)
        pyautogui.click(1428, 850)
    confirm_buy()

    # 购买探测
    # todo

    # for i in range(3):
    #     # 回到主页
    #     pyautogui.press("esc")  # 空格消除动画


def buy_self_rescue():
    # 切换到消耗品购买自救和探测
    find_and_click("./templates/consumables_button.png")
    find_and_click("./templates/tactical_items.png")
    find_and_click("./templates/self_rescue.png")
    find_and_click("./templates/common_buy_button.png")
    time.sleep(0.1)
    pyautogui.click(1119, 1299)


def exchange_battery():
    # 兑换机甲电池
    find_and_click("./templates/exchange_button.png")
    find_and_click("./templates/battery.png")
    find_and_click("./templates/common_buy_button.png")
    confirm_buy()


if __name__ == "__main__":
    time.sleep(1)
    print('开始工作台处理')
    woker()
    print('开始购买自救')
    buy_self_rescue()
    print('开始兑换电池')
    exchange_battery()
    print('购买勘察券')
    find_and_click("./templates/refresh_store.png")
    buy_coupon()

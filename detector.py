import cv2

def match_template(image, template_path):

    template = cv2.imread(
        template_path,
        cv2.IMREAD_GRAYSCALE
    )

    image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    result = cv2.matchTemplate(
        image,
        template,
        cv2.TM_CCOEFF_NORMED
    )

    _, score, _, max_loc = cv2.minMaxLoc(result)

    return score,max_loc
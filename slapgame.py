import random
import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
import time
import pygame
import os
import sys

# Initialize variables
startGame = False
gameMode = 1
imgBG = None
initialTime = time.time()
stateResult = False
playerMove = None
randomNumber = None
main_menu_flag = False
restart_flag = False
ai_hp = 5
player_hp = 5

# initialize pygame
pygame.init()
pygame.mixer.init()


# Sound files
resource_folder = os.path.dirname(os.path.abspath(__file__))
print(resource_folder)

slap = pygame.mixer.Sound(f"{resource_folder}\Resources\sounds\slap.mp3")
slap2 = pygame.mixer.Sound(f"{resource_folder}\Resources\sounds\slap2.mp3")
action_hand = pygame.mixer.Sound(
    f"{resource_folder}\Resources\sounds\hand.mp3")
win_snd = pygame.mixer.Sound(f"{resource_folder}\Resources\sounds\win.mp3")
lose_snd = pygame.mixer.Sound(f"{resource_folder}\Resources\sounds\lose.mp3")
music = pygame.mixer.Sound(f"{resource_folder}\Resources\sounds\edm.mp3")
key_snd = pygame.mixer.Sound(
    f"{resource_folder}\Resources\sounds\keyboard_snd.mp3")
you_lose_snd = pygame.mixer.Sound(
    f"{resource_folder}\Resources\sounds\you_lose.mp3")
you_win_snd = pygame.mixer.Sound(
    f"{resource_folder}\Resources\sounds\you_win.mp3")


# Screen settings
#
screen = "RPC - Slap Fight"
cv2.namedWindow(screen, cv2.WINDOW_NORMAL)
# cv2.setWindowProperty(screen, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
imgBG = cv2.imread(f"{resource_folder}\Resources\img\landing.png")
SCREEN_WIDTH = imgBG.shape[1]
SCREEN_HEIGHT = imgBG.shape[0]

CENTER_X = SCREEN_WIDTH // 2
CENTER_Y = SCREEN_HEIGHT // 2


def main():
    global startGame, initialTime, gameMode, cap, imgBG, stateResult, playerMove, randomNumber, main_menu_flag, restart_flag, ai_hp, player_hp, imgBG, stateResult,  playerMove, randomNumber, main_menu_flag, restart_flag
    cap = cv2.VideoCapture(0)
    cap.set(3, 640)
    cap.set(4, 480)
    mainMenu()


def mainScreen():
    imgBG = cv2.imread(f"{resource_folder}\Resources\img\landing.png")
    logo = cv2.imread(
        f'{resource_folder}\Resources\img\logo.png', cv2.IMREAD_UNCHANGED)
    space_bar = cv2.imread(
        f'{resource_folder}\Resources\img\space_bar.png', cv2.IMREAD_UNCHANGED)
    ai_easy = cv2.imread(
        f'{resource_folder}\Resources\img\easy2.png', cv2.IMREAD_UNCHANGED)
    ai_hard = cv2.imread(
        f'{resource_folder}\Resources\img\hard1.png', cv2.IMREAD_UNCHANGED)
    imgBG = cvzone.overlayPNG(imgBG, logo, (CENTER_X - logo.shape[1] // 2, 0))
    imgBG = cvzone.overlayPNG(
        imgBG, space_bar, (CENTER_X - space_bar.shape[1] // 2, 620))
    imgBG = cvzone.overlayPNG(imgBG, ai_easy, (0, 148))
    imgBG = cvzone.overlayPNG(imgBG, ai_hard, (761, 148))
    cv2.imshow(screen, imgBG)


def swap_ai_images(gameMode):
    global imgBG
    imgBG = cv2.imread(f"{resource_folder}\Resources\img\landing.png")
    logo = cv2.imread(
        f'{resource_folder}\Resources\img\logo.png', cv2.IMREAD_UNCHANGED)
    space_bar = cv2.imread(
        f'{resource_folder}\Resources\img\space_bar.png', cv2.IMREAD_UNCHANGED)
    ai_easy = cv2.imread(
        f'{resource_folder}\Resources\img\easy1.png', cv2.IMREAD_UNCHANGED)
    ai_hard = cv2.imread(
        f'{resource_folder}\Resources\img\hard1.png', cv2.IMREAD_UNCHANGED)
    imgBG = cvzone.overlayPNG(imgBG, logo, (CENTER_X - logo.shape[1] // 2, 0))
    imgBG = cvzone.overlayPNG(
        imgBG, space_bar, (CENTER_X - space_bar.shape[1] // 2, 620))
    imgBG = cvzone.overlayPNG(imgBG, ai_easy, (0, 148))
    imgBG = cvzone.overlayPNG(imgBG, ai_hard, (761, 148))
    cv2.imshow(screen, imgBG)
    if gameMode == 1:
        ai_easy = cv2.imread(
            f'{resource_folder}\Resources\img\easy2.png', cv2.IMREAD_UNCHANGED)
        ai_hard = cv2.imread(
            f'{resource_folder}\Resources\img\hard1.png', cv2.IMREAD_UNCHANGED)
    elif gameMode == 2:
        ai_easy = cv2.imread(
            f'{resource_folder}\Resources\img\easy1.png', cv2.IMREAD_UNCHANGED)
        ai_hard = cv2.imread(
            f'{resource_folder}\Resources\img\hard2.png', cv2.IMREAD_UNCHANGED)

    x_offset = 0
    y_offset = 148
    y1, y2 = y_offset, y_offset + ai_easy.shape[0]
    x1, x2 = x_offset, x_offset + ai_easy.shape[1]
    alpha_s = ai_easy[:, :, 3] / 255.0
    alpha_l = 1.0 - alpha_s
    for c in range(0, 3):
        imgBG[y1:y2, x1:x2, c] = (alpha_s * ai_easy[:, :, c] +
                                  alpha_l * imgBG[y1:y2, x1:x2, c])
    # Repeat for the second image
    x_offset = 761
    y_offset = 148
    y1, y2 = y_offset, y_offset + ai_hard.shape[0]
    x1, x2 = x_offset, x_offset + ai_hard.shape[1]
    alpha_s = ai_hard[:, :, 3] / 255.0
    alpha_l = 1.0 - alpha_s
    for c in range(0, 3):
        imgBG[y1:y2, x1:x2, c] = (alpha_s * ai_hard[:, :, c] +
                                  alpha_l * imgBG[y1:y2, x1:x2, c])
    cv2.imshow(screen, imgBG)


def mainMenu():
    global startGame, initialTime, gameMode, imgBG, cap, stateResult, playerMove, randomNumber
    print("mainMenu")
    # play music
    music.set_volume(.2)
    music.play(-1)
    #
    mainScreen()
    gameMode = 1
    while True:
        # Check for key presses
        key = cv2.waitKey(1) & 0xFF
        # Start the game
        if key == ord(" "):
            print("Start Game")
            # play keyboard sound
            key_snd.set_volume(1)
            key_snd.play()
            # playGame
            playGame()

        elif key == ord("1"):
            gameMode = 1  # easy
            key_snd.set_volume(1)
            key_snd.play()

            swap_ai_images(gameMode)

        elif key == ord("2"):
            gameMode = 2  # hard
            key_snd.set_volume(1)
            key_snd.play()

            swap_ai_images(gameMode)

        elif key == ord("m"):
            if music is not None:
                music.set_volume(0)
            pass

        elif key == ord("s"):
            if music is not None:
                music.set_volume(1)
            pass

        elif key == ord("q"):  # Press 'Q' to quit
            key_snd.set_volume(1)
            key_snd.play()
            print("Quit Game. See you next time")
            pygame.mixer.quit()
            pygame.quit()
            sys.exit()
            cap.release()
            cv2.destroyAllWindows()
            break


def playGame():
    # print(gameMode)
    winner = None
    playerMove = None
    randomNumber = None
    if gameMode == 1:  # easy
        player_hp = 5
        ai_hp = 5
    elif gameMode == 2:  # hard
        player_hp = 3
        ai_hp = 10

    timer = 0
    stateResult = False
    startGame = False
    scores = [0, 0]
    imgAI = None
    cap = cv2.VideoCapture(0)
    cap.set(3, 800)
    cap.set(4, 600)

    # Hand Detector
    detector = HandDetector(maxHands=1)

    # Main Loop
    while True:
        imgBG = cv2.imread(
            f"{resource_folder}\Resources\img\play_background.png")
        if imgBG is not None:
            cv2.imshow(screen, imgBG)

        success, img = cap.read()
        imgScaled = cv2.resize(img, None, fx=0.8, fy=0.8)
        imgScaled = imgScaled[:, 80:480]

        # Find Hands
        hands, img = detector.findHands(imgScaled)

        # video
        imgScaled = cv2.resize(imgScaled, (1195 - 795, 654 - 234))
        imgBG[CENTER_Y - 210: CENTER_Y + 210,
              CENTER_X - 200: CENTER_X + 200] = imgScaled

        # Ai avatar
        if gameMode == 1:  # easy
            ai_avatar = cv2.imread(
                f'{resource_folder}\Resources\img\maleeso_avatar.png', cv2.IMREAD_UNCHANGED)
            if ai_avatar is not None:
                imgBG = cvzone.overlayPNG(imgBG, ai_avatar, (1080, 0))
                cv2.imshow(screen, imgBG)

        elif gameMode == 2:  # hard
            ai_avatar = cv2.imread(
                f'{resource_folder}\Resources\img\wunsen_avatar.png', cv2.IMREAD_UNCHANGED)
            if ai_avatar is not None:
                imgBG = cvzone.overlayPNG(imgBG, ai_avatar, (1080, 0))
                cv2.imshow(screen, imgBG)

        # player Avata
        player_avatar = cv2.imread(
            f'{resource_folder}\Resources\img\player_avatar.png', cv2.IMREAD_UNCHANGED)
        if player_avatar is not None:
            imgBG = cvzone.overlayPNG(imgBG, player_avatar, (0, 0))
            cv2.imshow(screen, imgBG)

        # logo
        logo = cv2.imread(
            f'{resource_folder}\Resources\img\logo.png', cv2.IMREAD_UNCHANGED)
        if logo is not None:
            logo_resized = cv2.resize(logo, (0, 0), fx=0.6, fy=0.6)
            imgBG = cvzone.overlayPNG(
                imgBG, logo_resized, (CENTER_X - logo_resized.shape[1] // 2, 0))
            cv2.imshow(screen, imgBG)

        # Show your hand (Label)
        show_hand = cv2.imread(
            f'{resource_folder}\Resources\img\show_hand.png', cv2.IMREAD_UNCHANGED)
        if show_hand is not None:
            imgBG = cvzone.overlayPNG(
                imgBG, show_hand, (CENTER_X - show_hand.shape[1] // 2, 620))
            cv2.imshow(screen, imgBG)

        # Draw score text
            cv2.putText(imgBG, str(
                ai_hp - scores[0]), (1110, 250), cv2.FONT_HERSHEY_DUPLEX, 3, (0, 0, 255), 8)
            cv2.putText(imgBG, str(
                player_hp - scores[1]), (80, 250), cv2.FONT_HERSHEY_DUPLEX, 3, (0, 255, 0), 8)
            cv2.imshow(screen, imgBG)

        if startGame:
            if stateResult is False:
                timer = 3 - int(time.time() - initialTime)
                cv2.putText(imgBG, str(timer), (610, 320),
                            cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 8,)
                cv2.imshow(screen, imgBG)

                # countdown timer
                if timer <= 1:
                    stateResult = True

                    # AI Move
                    if hands:
                        playerMove = None
                        hand = hands[0]
                        fingers = detector.fingersUp(hand)

                        # print(fingers)
                        if fingers == [0, 0, 0, 0, 0]:
                            playerMove = 1  # Rock
                        if fingers == [1, 1, 1, 1, 1]:
                            playerMove = 2  # Paper
                        if fingers == [0, 1, 1, 0, 0]:
                            playerMove = 3  # Scissors

                        randomNumber = random.randint(1, 3)
                        imgAI = cv2.imread(
                            f"{resource_folder}\Resources\img\{randomNumber}_.png", cv2.IMREAD_UNCHANGED)
                        # sound effect
                        # action_hand.set_volume(1)
                        # action_hand.play()

                    # AI Wins
                    if ((playerMove == 3 and randomNumber == 1)
                        or (playerMove == 1 and randomNumber == 2)
                            or (playerMove == 2 and randomNumber == 3)):
                        scores[1] += 1
                        winner = 0

                    # Player Wins
                    if ((playerMove == 1 and randomNumber == 3)
                        or (playerMove == 2 and randomNumber == 1)
                            or (playerMove == 3 and randomNumber == 2)):
                        scores[0] += 1
                        winner = 1

        if stateResult:
            # Hand fighting
            if imgBG is not None:
                # AI Hand
                imgAI = cv2.imread(
                    f'{resource_folder}\Resources\img\{randomNumber}_.png', cv2.IMREAD_UNCHANGED)
                if imgAI is not None:
                    imgBG = cvzone.overlayPNG(imgBG, imgAI, (850, 310))
                    cv2.imshow(screen, imgBG)

                # Player Hand
                imgPlayer = cv2.imread(
                    f'{resource_folder}\Resources\img\{playerMove}_.png', cv2.IMREAD_UNCHANGED)
                if playerMove is not None:
                    imgPlayer = cv2.flip(imgPlayer, 1)  # flip
                    imgBG = cvzone.overlayPNG(imgBG, imgPlayer, (0, 310))
                    cv2.imshow(screen, imgBG)

                 # Draw score text
                cv2.putText(imgBG, str(ai_hp - scores[0]), (1110, 250),
                            cv2.FONT_HERSHEY_DUPLEX, 3, (0, 0, 255), 8)

                cv2.putText(imgBG, str(player_hp - scores[1]), (80, 250),
                            cv2.FONT_HERSHEY_DUPLEX, 3, (0, 255, 0), 8)
                cv2.imshow(screen, imgBG)

            if winner is not None:
                # Slap page
                if winner == 0:
                    imgBG = cv2.imread(
                        f"{resource_folder}\Resources\img\you_lose{gameMode}.png")
                    cv2.imshow(screen, imgBG)
                    win = cv2.imread(
                        f'{resource_folder}\Resources\img\lose.png', cv2.IMREAD_UNCHANGED)
                    imgBG = cvzone.overlayPNG(imgBG, win, (500, 200))
                    cv2.imshow(screen, imgBG)
                    slap.set_volume(.2)
                    slap.play()
                    cv2.waitKey(1000)
                    winner = None

                elif winner == 1:  # player win
                    imgBG = cv2.imread(
                        f"{resource_folder}\Resources\img\you_win{gameMode}.png")
                    cv2.imshow(screen, imgBG)
                    win = cv2.imread(
                        f'{resource_folder}\Resources\img\win.png', cv2.IMREAD_UNCHANGED)
                    imgBG = cvzone.overlayPNG(imgBG, win, (500, 200))
                    cv2.imshow(screen, imgBG)
                    slap2.set_volume(1)
                    slap2.play()
                    cv2.waitKey(1000)
                    winner = None

        # Game End

        if scores[0] == ai_hp or scores[1] == player_hp:
            # Delay
            cv2.waitKey(2000)

            if scores[1] == player_hp:
                print("YOU LOSE")
                # You lOSE
                imgBG = cv2.imread(
                    f"{resource_folder}\Resources\img\endlose.png")
                cv2.imshow(screen, imgBG)
                lose_snd.set_volume(1)
                lose_snd.play()
                you_lose_snd.set_volume(1)
                you_lose_snd.play()

            elif scores[0] == ai_hp:
                print("YOU WIN")
                # You win
                imgBG = cv2.imread(f"Resources/img/endwin{gameMode}.png")
                cv2.imshow(screen, imgBG)
                win_snd.set_volume(1)
                win_snd.play()
                you_win_snd.set_volume(1)
                you_win_snd.play()

            # wait key
            key = cv2.waitKey(0)

            if key == ord(" "):
                key_snd.set_volume(1)
                key_snd.play()
                print("Replay Game")
                scores = [0, 0]
                startGame = True
                initialTime = time.time()
                stateResult = False
                playerMove = None
                randomNumber = None

            elif key == ord("q"):
                print("Main manu")
                if music is not None:
                    music.stop()
                key_snd.set_volume(1)
                key_snd.play()
                startGame = False
                stateResult = False
                initialTime = 0
                scores = [0, 0]
                mainMenu()
                break

        # wait key to continue
        key = cv2.waitKey(1)
        if key == ord(" ") & 0xFF:  # Press 'Space' to continue
            key_snd.set_volume(1)
            key_snd.play()
            print("Continue")
            playerMove = None
            randomNumber = None
            startGame = True
            initialTime = time.time()
            stateResult = False

        elif key == ord("q"):
            print("Quit to Main manu")
            if music is not None:
                music.stop()
            key_snd.set_volume(1)
            key_snd.play()
            startGame = False
            stateResult = False
            initialTime = 0
            mainMenu()
            break

if __name__ == "__main__":
    main()


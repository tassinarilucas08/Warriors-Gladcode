espamaAtaque = False

def loop():
    global espamaAtaque
        
    if getAp() > 100:
        espamaAtaque = False
    
    if getHit():
        turnToLastHit()
        ambush()
        speak("vou te mostrar o professor opressor")
  
    if not getFarEnemy() and not getCloseEnemy(): 
        moveTo(12, 12)
        if getX() == 12 and getY() == 12:
            turn(60)

    if getAGI() >= 30:        
        if getINT() < 10:
            upgradeINT(5)
        elif getSTR() <10:
            upgradeSTR(5)
        else:
            upgradeAGI(5)
    else:
        upgradeAGI(5)
        
    if getCloseEnemy() or getFarEnemy():
        attackRanged(getTargetX(), getTargetY())
        if doYouSeeMe():
            stepLeft()
            stepLeft()
            stepLeft()
            if getX() <= 0 or getY () >= 25:
                stepRight()
                stepRight()
                stepRight()
        else:
            attackRanged(getTargetX(), getTargetY())
        speak("ta no notion!")
        if howManyEnemies() > 1:
            if not isBurning() and getAp() >= 120:
                fireball(getTargetX(), getTargetY())
                speak("se ficar conversando eu não vou explicar dnv")

    if getX() < 13 and getY() < 13:
        x = getX()
        y = getY()
        if not isSafeHere() or not isSafeThere(x - 1 , y - 1):
            turnToAngle(90)
            stepForward()
            stepRight()
            
    elif getX() < 13 and getY() > 12:
        x = getX()
        y = getY()
        if not isSafeHere() or not isSafeThere(x - 1 , y + 1):
            turnToAngle(90)
            stepForward()
            stepLeft()
            
    elif getX() > 12 and getY() < 13:
        x = getX()
        y = getY()
        if not isSafeHere() or not isSafeThere(x + 1 , y - 1):
            turnToAngle(270)
            stepForward()
            stepLeft()
        
    elif getX() > 12 and getY() > 12:
        x = getX()
        y = getY()
        if not isSafeHere() or not isSafeThere(x + 1 , y + 1):
            turnToAngle(270)
            stepForward()
            stepRight()
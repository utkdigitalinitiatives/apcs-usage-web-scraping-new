def NexisUni(usageYear):
    from selenium import webdriver
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support.ui import Select
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By
    import pandas as pd
    import time
    import re
    from datetime import datetime
    import getpass
        
    # Input the URL for the main website here
    vendorURL = 'https://accountinsights.lexisnexis.com/'

    # Set the Current OS for surfing the web
    ## Will likely be Edge, but can change to Chrome or FireFox if necessary
    driver = webdriver.Edge()
    
    username = getpass.getpass('Enter the Username Here:')
    password = getpass.getpass('Enter the Password Here:')

    if usageYear < 2022:
        raise ValueError('Usage is not available for years prior to 2022.')


    match usageYear:
        case 2022:
            xPathEnd = '2022-4'
        case 2023:
            xPathEnd = '2023-3'
        case 2024:
            xPathEnd = '2024-2'
        case 2025:
            xPathEnd = '2025-1'
        case 2026:
            xPathEnd = '2026-0'
    
    # Log into the website
    driver.get(vendorURL)

    # Input the username and password, then log in
    
    ## Separate webpages for this website
    try:
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//*[@id="userid"]'))) #To ensure the webpage loads before trying, and it is a long load
        driver.find_element(By.XPATH, '//*[@id="userid"]').send_keys(username)
        driver.find_element(By.XPATH, '//*[@id="signInSbmtBtn"]').click()
    except:
        raise ReferenceError('Login webpage not found. Double-check the URL; if it is correct, then update the XPATH in the code.')

    try:
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, '//*[@id="password"]'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '//*[@id="password"]').send_keys(password)
        driver.find_element(By.XPATH, '//*[@id="next"]').click()
    except:
        raise ReferenceError('Second login webpage not found. Double-check the URL; if it is correct, then update the XPATH in the code.')


    # Exit the Tutorial Page

    try:
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//*[@id="btn_QT_Back"]'))) #Another long load here
        driver.find_element(By.XPATH, '//*[@id="btn_QT_Back"]').click()
    except:
        raise ReferenceError('Tutorial page not found. Double-check login information. If logged in and this page did not appear, comment out this code. Otherwise, update the XPATH.')


    # Go to the Usage Page

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="nav-usage-report"]')))
        driver.find_element(By.XPATH, '//*[@id="nav-usage-report"]').click()
    except:
        raise ReferenceError('Usage page not found. Update the XPATH.')



    # Change the Usage Year
    try:
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//*[@id="alloc-select"]/div'))) #Another long load here
        driver.find_element(By.XPATH, '//*[@id="alloc-select"]/div').click()
    except:
        raise ReferenceError('Usage Year dropdown not found. Update the XPATH.')

    try:
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//*[@id="'+xPathEnd+'"]'))) #Another long load here
        driver.find_element(By.XPATH, '//*[@id="'+xPathEnd+'"]').click()
    except:
        raise ReferenceError('Usage Year option not found. Update the XPATH.')


    # Download the Usage Report
    try:
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//*[@id="btnDownloadCAReport"]'))) #Another long load here
        driver.find_element(By.XPATH, '//*[@id="btnDownloadCAReport"]').click()
    except:
        raise ReferenceError('Download button not found. Update the XPATH.')



    keyword = input('When the report appears in Downloads, type anything here to close the browser.')

    driver.close()


def NexisUni_Info():
    print('Input keys needed:')
    print('Usage Year - YYYY format. Usage for the entirely of this year will be the only usage automatically downloaded.')


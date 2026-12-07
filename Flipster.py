def Flipster(startMonth, startYear, endMonth, endYear):
    from selenium import webdriver
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support.ui import Select
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By
    from selenium.webdriver import ActionChains
    import pandas as pd
    import time
    import re
    import getpass
    # Flipster


    yearString = re.compile('[0-9][0-9][0-9][0-9]')

    if yearString.fullmatch(str(startYear)) == None:
        raise SyntaxError('Starting year must be in YYYY format.')
    elif yearString.fullmatch(str(endYear)) == None:
        raise SyntaxError('Ending year must be in YYYY format.')

    if startYear < 2023:
        raise ValueError('Usage is only stored from 2023 onwards.')

    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    
    if any(startMonth in x  for x in months) == False:
        raise SyntaxError('Full month names are required for this function.')
    elif any(endMonth in x  for x in months) == False:
        raise SyntaxError('Full month names are required for this function.')


    match startMonth:
        case 'January':
            startMonthString = '1'
        case 'February':
            startMonthString = '2'
        case 'March':
            startMonthString = '3'
        case 'April':
            startMonthString = '4'
        case 'May':
            startMonthString = '5'
        case 'June':
            startMonthString = '6'
        case 'July':
            startMonthString = '7'
        case 'August':
            startMonthString = '8'
        case 'September':
            startMonthString = '9'
        case 'October':
            startMonthString = '10'
        case 'November':
            startMonthString = '11'
        case 'December':
            startMonthString = '12'


    match endMonth:
        case 'January':
            endMonthString = '1'
        case 'February':
            endMonthString = '2'
        case 'March':
            endMonthString = '3'
        case 'April':
            endMonthString = '4'
        case 'May':
            endMonthString = '5'
        case 'June':
            endMonthString = '6'
        case 'July':
            endMonthString = '7'
        case 'August':
            endMonthString = '8'
        case 'September':
            endMonthString = '9'
        case 'October':
            endMonthString = '10'
        case 'November':
            endMonthString = '11'
        case 'December':
            endMonthString = '12'

    match startYear:
        case 2023:
            startYearString = '1'
        case 2024:
            startYearString = '2'
        case 2025:
            startYearString = '3'
        case 2026:
            startYearString = '4'

    match endYear:
        case 2023:
            endYearString = '1'
        case 2024:
            endYearString = '2'
        case 2025:
            endYearString = '3'
        case 2026:
            endYearString = '4'
    
    
    # Input the URL for the main website here
    vendorURL = 'https://eadmin.ebscohost.com/eadmin/login.aspx?ReturnUrl=%2feadmin%2f'

    # Set the Current OS for surfing the web
    ## Will likely be Edge, but can change to Chrome or FireFox if necessary
    driver = webdriver.Edge()

    username = getpass.getpass('Enter the Username Here:')
    password = getpass.getpass('Enter the Password Here:')
    
    # Log into the website
    driver.get(vendorURL)

    
    # Input the username and password, then log in

    try:
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, '//*[@id="UserName"]'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="UserName"]').send_keys(username)
        driver.find_element(By.XPATH, '//*[@id="Password"]').send_keys(password)
        driver.find_element(By.XPATH, '//*[@id="Submit"]').click()
    except:
        raise ReferenceError('Login page not found. Double-check the URL and login information; if it is correct, then update the XPATH in the code.')   

    
    # Go to the Reports & Statistics tab
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="custServiceHeader_toolbar_lnkReports"]'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="custServiceHeader_toolbar_lnkReports"]').click()
    except:
        raise ReferenceError('Reports and Statistics tab not found. Double-check the login; if it is correct, then update the XPATH.')


    # Go to the Flipster Usage Reports
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="LibUsageReportItem"]/a'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="LibUsageReportItem"]/a').click()
    except:
        raise ReferenceError('Flipster Usage Reports button not found. Update the XPATH.')


    # Download Reports - Platform Usage (PR1)

    ## Change Report Type

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Definitions"]'))) #To ensure the webpage loads before filling out the form
        select = Select(driver.find_element(By.XPATH, '//*[@id="Definitions"]'))
        select.select_by_visible_text('Platform Usage Report')
    except:
        raise ReferenceError('Report Type dropdown not found. Update the XPATH.')

    
    ## Choose Start Year

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[2]/div/button'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[2]/div/button').click()
    except:
        raise ReferenceError('Start year dropdown not found. Update the XPATH.')


    

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[2]/div/div/ul/li['+startYearString+']'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[2]/div/div/ul/li['+startYearString+']').click()
    except:
        raise ReferenceError('Year option not found. If the year is older than 2023, then the data is not available and the year needs to be updated. Otherwise, update the XPATH.')

    
    ## Choose Start Month
    
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[1]/div/button'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[1]/div/button').click()
    except:
        raise ReferenceError('Start month dropdown not found. Update the XPATH.')


    

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[1]/div/div/ul/li['+startMonthString+']'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[1]/div/div/ul/li['+startMonthString+']').click()
    except:
        raise ReferenceError('Month option not found. Update the XPATH.')
   
    
    ## Choose End Year

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[4]/div/button'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[4]/div/button').click()
    except:
        raise ReferenceError('End year dropdown not found. Update the XPATH.')


    

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[4]/div/div/ul/li['+endYearString+']'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[4]/div/div/ul/li['+endYearString+']').click()
    except:
        raise ReferenceError('Year option not found. Update the XPATH.')



    ## Choose End Month

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[3]/div/button'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[3]/div/button').click()
    except:
        raise ReferenceError('End month dropdown not found. Update the XPATH.')




    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[3]/div/div/ul/li['+endMonthString+']'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[3]/div/div/ul/li['+endMonthString+']').click()
    except:
        raise ReferenceError('Month option not found. Update the XPATH.')



    ## Create Report for Download
    
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="exportReport"]'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="exportReport"]').click()
    except:
        raise ReferenceError('Create Report button not found. Update the XPATH.')


    print('PR1 report downloading. Wait for next report...')
    time.sleep(5)


    # Download Reports - Title Usage (TR1)

    ## Change Report Type

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Definitions"]'))) #To ensure the webpage loads before filling out the form
        select = Select(driver.find_element(By.XPATH, '//*[@id="Definitions"]'))
        select.select_by_visible_text('Title Usage Report')
    except:
        raise ReferenceError('Report Type dropdown not found. Update the XPATH.')

    
    ## Choose Start Year

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[2]/div/button'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[2]/div/button').click()
    except:
        raise ReferenceError('Start year dropdown not found. Update the XPATH.')


    

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[2]/div/div/ul/li['+startYearString+']'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[2]/div/div/ul/li['+startYearString+']').click()
    except:
        raise ReferenceError('Year option not found. If the year is older than 2023, then the data is not available and the year needs to be updated. Otherwise, update the XPATH.')

    
    ## Choose Start Month
    
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[1]/div/button'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[1]/div/button').click()
    except:
        raise ReferenceError('Start month dropdown not found. Update the XPATH.')


    

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[1]/div/div/ul/li['+startMonthString+']'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[1]/div/div/ul/li['+startMonthString+']').click()
    except:
        raise ReferenceError('Month option not found. Update the XPATH.')
   
    
    ## Choose End Year

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[4]/div/button'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[4]/div/button').click()
    except:
        raise ReferenceError('End year dropdown not found. Update the XPATH.')


    

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[4]/div/div/ul/li['+endYearString+']'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[4]/div/div/ul/li['+endYearString+']').click()
    except:
        raise ReferenceError('Year option not found. Update the XPATH.')



    ## Choose End Month

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[3]/div/button'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[3]/div/button').click()
    except:
        raise ReferenceError('End month dropdown not found. Update the XPATH.')


    

    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="monthRangeControl"]/span[3]/div/div/ul/li['+endMonthString+']'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="monthRangeControl"]/span[3]/div/div/ul/li['+endMonthString+']').click()
    except:
        raise ReferenceError('Month option not found. Update the XPATH.')



    ## Create Report for Download
    
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="exportReport"]'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="exportReport"]').click()
    except:
        raise ReferenceError('Create Report button not found. Update the XPATH.')

    print('TR1 downloading...')
    time.sleep(5)


    
    # Go to the Download Reports tab
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="app"]/div/div/div[2]/ul/li[2]/a'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="app"]/div/div/div[2]/ul/li[2]/a').click()
    except:
        raise ReferenceError('Download Reports tab not found. Update the XPATH.')


    # Download the PR1
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="downloadgrid"]/div[2]/table[2]/tbody/tr[2]/td[6]/div/div/a[2]'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="downloadgrid"]/div[2]/table[2]/tbody/tr[2]/td[6]/div/div/a[2]').click()
    except:
        raise ReferenceError('PR1 Export to Excel button not found. Was the PR1 generated? If so, update the XPATH.')

    time.sleep(1.5)

    # Download the TR1
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="downloadgrid"]/div[2]/table[2]/tbody/tr[1]/td[6]/div/div/a[2]'))) #To ensure the webpage loads before filling out the form
        driver.find_element(By.XPATH, '//*[@id="downloadgrid"]/div[2]/table[2]/tbody/tr[1]/td[6]/div/div/a[2]').click()
    except:
        raise ReferenceError('TR1 Export to Excel button not found. Was the TR1 generated? If so, update the XPATH.')



    keyword = input('Once both reports appear in Downloads, type anything to close the browser.')


    driver.close()
    

def Flipster_Info():
    print('Keys needed:')
    print('Start month - Full month name needed.')
    print('Start year - YYYY format.')
    print('End month - Full month name needed.')
    print('End year - YYYY format.')
    print('')
    print('Reports will not download if the date range requested is longer than 12 months.')








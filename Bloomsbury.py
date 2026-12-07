def Bloomsbury():
    from selenium import webdriver
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support.ui import Select
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By
    import pandas as pd
    import time
    import re
    import getpass
    # Bloomsbury

    # Input the URL for the main website here
    vendorURL = 'https://sams-sigma.com/app/login?publisherId=74'
     
    
    # Set the Current OS for surfing the web
    ## Will likely be Edge, but can change to Chrome or FireFox if necessary
    driver = webdriver.Edge()

    username = getpass.getpass('Enter the Username Here:')
    password = getpass.getpass('Enter the Password Here:')
    
    
    # Log into the website
    driver.get(vendorURL)
    
    try:
        WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="_r_0_"]'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '//*[@id="_r_0_"]').send_keys(username)
        driver.find_element(By.XPATH, '//*[@id="_r_1_"]').send_keys(password)
        driver.find_element(By.XPATH, '//*[@id="root"]/div/div[3]/form/div[4]/div/button').click()
    except:
        raise ReferenceError('Login webpage not found. Double-check the URL; if it is correct, then update the XPATH in the code.')
    
    
    # Switch to the University of Tennessee, Knoxville account
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/div[1]/div[1]/div[2]/div/div/div/div/div/div/div/input'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/div[1]/div[1]/div[2]/div/div/div/div/div/div/div/input').click()
    except:
        raise ReferenceError('Account dropdown not found. Double-check the login information; if it is correct, then update the XPATH.')


    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="autocomplete-header-option-1"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="autocomplete-header-option-1"]').click()
    except:
        raise ReferenceError('UT Knoxville tab not found. Double-check the login information; if it is correct, then update the XPATH.')


    time.sleep(5)
    
    # Go to Reports
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/div/section/div[2]/div[3]/div[5]/a/div[2]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/div/section/div[2]/div[3]/div[5]/a/div[2]').click()
    except:
        raise ReferenceError('Reports button not found. Double-check the login information; if it is correct, then update the XPATH.')


    # Go to the COUNTER button
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/div/section/div[2]/div/div[2]/a[3]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/div/section/div[2]/div/div[2]/a[3]').click()
    except:
        raise ReferenceError('COUNTER button not found. Double-check the login information; if it is correct, then update the XPATH.')


    # Select the Report - DR Database Master Report
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-1-input"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-1-input"]').click()
    except:
        raise ReferenceError('Report dropdown not found. Double-check the login information; if it is correct, then update the XPATH.')       


    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-1-option-195"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-1-option-195"]').click()
    except:
        raise ReferenceError('DR report button not found. Double-check the login information; if it is correct, then update the XPATH.')   

    
    print('Input the start and end date into the boxes below. The code will continue shortly.')
    time.sleep(15)

        

    ## Download the report
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/div/section/div[2]/div/div[2]/div[11]/div[1]/button'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/div/section/div[2]/div/div[2]/div[11]/div[1]/button').click()        
    except:
        raise TimeoutError('Download report button not found. Update the XPATH in the code.') 


    print('DR downloading. Click on Download under Report link once the button appears. The next report will download shortly.')
    time.sleep(35)


    # Go to the COUNTER button
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a').click()
    except:
        raise ReferenceError('COUNTER button not found. Double-check the login information; if it is correct, then update the XPATH.')  


    # Select the Report - DR_D1 Database Search and Item Usage
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-2-input"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-2-input"]').click()
    except:
        raise ReferenceError('Report dropdown not found. Double-check the login information; if it is correct, then update the XPATH.')       


    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-2-option-196"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-2-option-196"]').click()
    except:
        raise ReferenceError('DR report button not found. Double-check the login information; if it is correct, then update the XPATH.')   

    
    print('Input the start and end date into the boxes below. The code will continue shortly.')
    time.sleep(15)

        

    ## Download the report
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/div/section/div[2]/div/div[2]/div[11]/div[1]/button'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/div/section/div[2]/div/div[2]/div[11]/div[1]/button').click()        
    except:
        raise TimeoutError('Download report button not found. Update the XPATH in the code.') 


    print('DR_D1 downloading. Click on Download under Report link once the button appears. The next report will download shortly.')
    time.sleep(35)


    # Go to the COUNTER button
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a').click()
    except:
        raise ReferenceError('COUNTER button not found. Double-check the login information; if it is correct, then update the XPATH.')  
    
    
    # Select the Report - IR_M1 Multimedia Item Requests
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-3-input"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-3-input"]').click()
    except:
        raise ReferenceError('Report dropdown not found. Double-check the login information; if it is correct, then update the XPATH.')       


    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-3-option-199"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-3-option-199"]').click()
    except:
        raise ReferenceError('DR report button not found. Double-check the login information; if it is correct, then update the XPATH.')  

    
    print('Input the start and end date into the boxes below. The code will continue shortly.')
    time.sleep(15)

        

    ## Download the report
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input').click()        
    except:
        raise TimeoutError('Download report button not found. Update the XPATH in the code.') 


    print('IR_M1 downloading. Click on Download under Report link once the button appears. The next report will download shortly.')
    time.sleep(35)


    # Go to the COUNTER button
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a').click()
    except:
        raise ReferenceError('COUNTER button not found. Double-check the login information; if it is correct, then update the XPATH.')  
    
    
    # Select the Report - PR Platform Master Report
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-4-input"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-4-input"]').click()
    except:
        raise ReferenceError('Report dropdown not found. Double-check the login information; if it is correct, then update the XPATH.')       


    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-4-option-200"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-4-option-200"]').click()
    except:
        raise ReferenceError('DR report button not found. Double-check the login information; if it is correct, then update the XPATH.')  

    
    print('Input the start and end date into the boxes below. The code will continue shortly.')
    time.sleep(15)

        

    ## Download the report
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input').click()        
    except:
        raise TimeoutError('Download report button not found. Update the XPATH in the code.') 


    print('PR downloading. Click on Download under Report link once the button appears. The next report will download shortly.')
    time.sleep(35)    
    

    # Go to the COUNTER button
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a').click()
    except:
        raise ReferenceError('COUNTER button not found. Double-check the login information; if it is correct, then update the XPATH.')  
    
    
    # Select the Report - PR_P1 Platform Usage Report
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-5-input"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-5-input"]').click()
    except:
        raise ReferenceError('Report dropdown not found. Double-check the login information; if it is correct, then update the XPATH.')       


    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-5-option-201"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-5-option-201"]').click()
    except:
        raise ReferenceError('DR report button not found. Double-check the login information; if it is correct, then update the XPATH.')  

    
    print('Input the start and end date into the boxes below. The code will continue shortly.')
    time.sleep(15)

        

    ## Download the report
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input').click()        
    except:
        raise TimeoutError('Download report button not found. Update the XPATH in the code.') 


    print('PR_P1 downloading. Click on Download under Report link once the button appears. The next report will download shortly.')
    time.sleep(35)       






    # Go to the COUNTER button
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a').click()
    except:
        raise ReferenceError('COUNTER button not found. Double-check the login information; if it is correct, then update the XPATH.')  
    
    
    # Select the Report - TR Title Master Report
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-6-input"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-6-input"]').click()
    except:
        raise ReferenceError('Report dropdown not found. Double-check the login information; if it is correct, then update the XPATH.')       


    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-6-option-200"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-6-option-200"]').click()
    except:
        raise ReferenceError('DR report button not found. Double-check the login information; if it is correct, then update the XPATH.')  

    
    print('Input the start and end date into the boxes below. The code will continue shortly.')
    time.sleep(15)

        

    ## Download the report
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input').click()        
    except:
        raise TimeoutError('Download report button not found. Update the XPATH in the code.') 


    print('TR downloading. Click on Download under Report link once the button appears. The next report will download shortly.')
    time.sleep(25)        


      


    # Go to the COUNTER button
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="root"]/div/main/aside/nav/div/ul/li[6]/div[2]/ul/li[3]/div/a').click()
    except:
        raise ReferenceError('COUNTER button not found. Double-check the login information; if it is correct, then update the XPATH.')  
    
    
    # Select the Report - TR_B3 
    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-7-input"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-7-input"]').click()
    except:
        raise ReferenceError('Report dropdown not found. Double-check the login information; if it is correct, then update the XPATH.')       


    try:
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.XPATH, '//*[@id="grouped-ac-7-option-203"]'))) #To ensure the webpage loads before trying, it takes a while
        driver.find_element(By.XPATH, '//*[@id="grouped-ac-7-option-203"]').click()
    except:
        raise ReferenceError('DR report button not found. Double-check the login information; if it is correct, then update the XPATH.')  

    
    print('Input the start and end date into the boxes below. The code will continue shortly.')
    time.sleep(15)
        

    ## Download the report
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input'))) #To ensure the webpage loads before trying
        driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/div/div/div/div/div/div[3]/div/div/div/div[3]/ui-view/div/div/div/form/div/div[9]/div/div/input').click()        
    except:
        raise TimeoutError('Download report button not found. Update the XPATH in the code.') 

   
    
    keyword = input('TR_B3 downloading. Once the report is downloaded, type anything here to close the browser.')

    driver.close()


def Bloomsbury_Info():
    print('No keys needed.')
    print('')
    print('This code downloads the following reports: DR, DR_D1, IR_M1, PR, PR_P1, TR, TR_B3.')
    print('The start and end date will need to be manually input into each report. Then, each report will need to be manually downloaded.')
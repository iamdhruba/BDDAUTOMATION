Feature: Verifying registration functionality 

    @sanity
    Scenario:  registration with valid data 
    Given User is on registration Page 
    when User enters firstname
    And User enters lastname
    And User enters month
    And User enters day 
    And User enters year
    And User click gender 
    And User enters email
    And User enters password 
    And User click on Signup button
    Then User should be registered successfully

    @smoke
    Scenario:   registration with duplicate email data
    Given User is on registration Page 
    When User enters firstname
    AND User enters lastname
    AND User enters month
    AND User enters day 
    AND User enters year
    AND User click gender 
    AND User enters email
    AND User enters password 
    AND User click on Signup button
    Then User should get duplicate email message

    Scenario:  registration with invalid data
    Given User is on registration Page 
    When User enters firstname
    AND User enters lastname
    AND User enters month
    AND User enters day 
    AND User enters year
    AND User click gender 
    AND User enters email
    AND User enters password 
    AND User click on Signup button
    Then User should be registered successfully



 

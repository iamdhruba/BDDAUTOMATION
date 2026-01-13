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

    @smoke @critical
    Scenario:   registration with duplicate email data
    Given User is on registration Page 
    When User enters firstname
    And User enters lastname
    And User enters month
    And User enters day 
    And User enters year
    And User click gender 
    And User enters email
    And User enters password 
    And User click on Signup button
    Then User should get duplicate email message

    Scenario:  registration with invalid data
    Given User is on registration Page 
    When User enters firstname
    And User enters lastname
    And User enters month
    And User enters day 
    And User enters year
    And User click gender 
    And User enters email
    And User enters password 
    And User click on Signup button
    Then User should be registered successfully



 

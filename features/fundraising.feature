Feature: Charity Fundraising Tracker

  As a fundraising coordinator
  I want to track campaign donations
  So that I can monitor fundraising progress

  Scenario: Add a valid donation

    Given a fundraising campaign with a target of 1000
    When a donation of 250 is received
    Then the total raised should be 250

  Scenario: Reject an invalid donation

    Given a fundraising campaign with a target of 1000
    When a donation of -50 is received
    Then the donation should be rejected

  Scenario: Calculate campaign progress

    Given a campaign target of 1000 with 500 already raised
    When the progress is calculated
    Then the campaign progress should be 50
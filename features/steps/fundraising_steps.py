from behave import given, when, then
from fundraising import FundraisingCampaign


@given('a fundraising campaign with a target of {target:d}')
def step_given_campaign(context, target):

    context.campaign = FundraisingCampaign(target)


@when('a donation of {amount:d} is received')
def step_when_donation(context, amount):

    context.result = context.campaign.add_donation(amount)


@then('the total raised should be {expected:d}')
def step_then_total(context, expected):

    assert context.campaign.get_total_raised() == expected


@then('the donation should be rejected')
def step_then_rejected(context):

    assert context.result is False


@given('a campaign target of {target:d} with {raised:d} already raised')
def step_given_progress(context, target, raised):

    context.campaign = FundraisingCampaign(target)
    context.campaign.total_raised = raised


@when('the progress is calculated')
def step_when_progress(context):

    context.progress = (
        context.campaign.get_progress_percentage()
    )


@then('the campaign progress should be {expected:d}')
def step_then_progress(context, expected):

    assert context.progress == expected
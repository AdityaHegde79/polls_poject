from django.test import TestCase
from django.urls import reverse
from .models import Poll, Choice

class PollsViewTests(TestCase):
    def setUp(self):
        self.poll = Poll.objects.create(question="What's up?")
        self.choice = Choice.objects.create(poll=self.poll, choice_text="Not much")

    def test_poll_list(self):
        response = self.client.get(reverse('poll_list'))
        self.assertEqual(response.status_code, 200)

    def test_poll_detail(self):
        response = self.client.get(reverse('poll_detail', args=[self.poll.id]))
        self.assertEqual(response.status_code, 200)

    def test_results(self):
        response = self.client.get(reverse('results', args=[self.poll.id]))
        self.assertEqual(response.status_code, 200)

    def test_vote_no_choice(self):
        response = self.client.post(reverse('vote', args=[self.poll.id]))
        self.assertEqual(response.status_code, 200) # Expect to render detail with error

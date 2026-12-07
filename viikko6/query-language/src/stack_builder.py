from matchers import All, And, HasAtLeast, HasFewerThan, Or, PlaysIn


class QueryBuilder:
    def __init__(self, matchers=()):
        self._matchers = matchers

    def plays_in(self, team):
        return self._with(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._with(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._with(HasFewerThan(value, attr))

    def one_of(self, *queries):
        return self._with(Or(*(query.build() for query in queries)))

    def _with(self, matcher):
        return QueryBuilder(self._matchers + (matcher,))

    def build(self):
        if not self._matchers:
            return All()

        return And(*self._matchers)


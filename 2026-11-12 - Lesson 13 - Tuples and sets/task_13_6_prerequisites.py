# Lesson 13 - Task 13.6 (STRETCH) - Check prerequisites
# Required: {"python","git"}. Typed text: " python SQL python ". Normalise case and spaces.
# Report whether ready, what is missing and what is extra.  Ready: False. Missing: git. Extra: sql.

required = {"python", "git"}
entered = " python SQL python "

known = set(entered.lower().split())

print("Ready:", required <= known)
print("Missing:", sorted(required - known))
print("Extra:", sorted(known - required))

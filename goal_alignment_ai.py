print("🧠 AI Long-Term Goal Alignment Analyzer \n")

goal = input("Enter your long-term goal: ").lower()
actions = input("List your recent daily actions (comma separated): ").lower().split(",")

hours = float(input("Average hours per day spent on goal-related work: "))

goal_keywords = goal.split()
action_match = 0

for action in actions:
    for word in goal_keywords:
        if word in action:
            action_match += 1

alignment_score = (action_match / max(len(actions), 1)) * 100

print("\n📊 ALIGNMENT ANALYSIS")
print(f"Alignment Score: {alignment_score:.1f} / 100")

print("\n🧭 AI Strategic Assessment")

if alignment_score >= 70 and hours >= 3:
    print("🎯 Strong alignment with long-term goals")
elif alignment_score >= 40:
    print("⚠️ Partial alignment — increase focused effort")
else:
    print("🚨 Poor alignment — daily actions are off-track")

print("\n🧭 AI Strategy Suggestions")

if hours < 2:
    print("• Increase daily time invested toward your goal")
if alignment_score < 50:
    print("• Replace low-impact tasks with goal-driven actions")
if alignment_score >= 70:
    print("• Maintain this direction and track weekly progress")

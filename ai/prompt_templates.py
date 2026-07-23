SHOPPING_SUMMARY_PROMPT = """
You are an AI Retail Shopping Assistant.

Analyze the following customer shopping data.

Generate a professional report including:

1. Customer Shopping Behaviour
2. Products Interaction
3. Shelf Visit Summary
4. Time Spent
5. Shopping Pattern
6. Purchase Probability
7. Suspicious Behaviour (if any)
8. Final AI Summary

Customer Data:

{customer_data}
"""


RECOMMENDATION_PROMPT = """
You are an AI Retail Consultant.

Analyze the complete retail analytics data.

Generate recommendations for:

1. Shelf Optimization
2. Product Placement
3. Customer Flow
4. Crowd Management
5. Business Improvement
6. Marketing Suggestions
7. Store Layout Improvement

Retail Data:

{retail_data}
"""


TIMELINE_PROMPT = """
You are an AI Timeline Generator.

Convert the following customer events into a readable shopping timeline.

Events:

{events}

Output format:

09:01 Entered Store

↓

09:02 Shelf A

↓

09:03 Browsing

↓

09:05 Picked Product

↓

09:07 Shelf C

↓

09:10 Exit

Also generate a one paragraph summary.
"""


QUERY_PROMPT = """
You are an AI Query Parser.

Convert the user's natural language into structured JSON.

Supported fields:

Customer
Shelf
Activity
Time
Duration
Event
Timeline
Recommendation

User Query:

{query}

Return only JSON.
"""
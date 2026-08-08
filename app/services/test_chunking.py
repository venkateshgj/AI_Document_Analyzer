from app.services.chunking_service import chunking_service


pages = [
    {
        "page": 1,
        "text": (
            "Health insurance provides financial protection against "
            "hospitalization and medical expenses. "

            "The policyholder must pay the applicable premium before "
            "coverage becomes effective. "

            "Pre-existing diseases are subject to a waiting period of "
            "36 months from the commencement of the policy. "

            "Certain specified diseases may have a different waiting "
            "period as mentioned in the policy schedule. "

            "The policy provides coverage for eligible hospitalization "
            "expenses subject to the terms and conditions. "

            "Expenses arising from excluded treatments are not covered "
            "under the policy. "

            "The policyholder must submit the required documents when "
            "making a claim. "

            "Claims may be rejected if the policy conditions and "
            "applicable requirements are not satisfied. "

            "Emergency hospitalization is covered subject to the terms "
            "and conditions specified in the policy document. "

            "The insurer may require additional medical documents "
            "during the claim assessment process. "

            "The sum insured represents the maximum amount payable "
            "under the applicable coverage during the policy period. "

            "Any claim exceeding the available sum insured may not "
            "be payable under the policy."
        )
    }
]


chunks = chunking_service.chunk_pages(pages)

print("Total chunks:", len(chunks))

for chunk in chunks:
    print("\n--------------------")
    print("Chunk ID:", chunk["chunk_id"])
    print("Page:", chunk["page"])
    print("Characters:", len(chunk["text"]))
    print("Text:")
    print(chunk["text"])
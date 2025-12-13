import { Box, Heading, Text, VStack } from "@chakra-ui/react"
import { createFileRoute } from "@tanstack/react-router"

export const Route = createFileRoute("/_layout/admin")({
  component: AdminPage,
})

function AdminPage() {
  return (
    <VStack gap={6} align="stretch">
      <Box>
        <Heading size="xl" mb={2}>
          Admin Panel
        </Heading>
        <Text color="gray.600">Manage users and system settings</Text>
      </Box>

      <Box p={8} borderWidth="1px" borderRadius="lg" textAlign="center">
        <Text color="gray.500">Admin features coming soon</Text>
      </Box>
    </VStack>
  )
}

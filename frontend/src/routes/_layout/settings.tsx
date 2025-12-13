import { Box, Heading, Text, VStack } from "@chakra-ui/react"
import { createFileRoute } from "@tanstack/react-router"

export const Route = createFileRoute("/_layout/settings")({
  component: SettingsPage,
})

function SettingsPage() {
  return (
    <VStack gap={6} align="stretch">
      <Box>
        <Heading size="xl" mb={2}>
          Settings
        </Heading>
        <Text color="gray.600">Manage your account settings</Text>
      </Box>

      <Box p={8} borderWidth="1px" borderRadius="lg" textAlign="center">
        <Text color="gray.500">Settings panel coming soon</Text>
      </Box>
    </VStack>
  )
}

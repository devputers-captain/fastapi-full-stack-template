import { Button } from "@/components/ui/button"
import { useAuth } from "@/hooks/useAuth"
import { useCustomToast } from "@/hooks/useCustomToast"
import { Box, Container, Heading, Input, Stack, Text, VStack } from "@chakra-ui/react"
import { createFileRoute, useNavigate } from "@tanstack/react-router"
import { useState } from "react"

export const Route = createFileRoute("/signup")({
  component: SignupPage,
})

function SignupPage() {
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [fullName, setFullName] = useState("")
  const [isLoading, setIsLoading] = useState(false)
  const { signup } = useAuth()
  const navigate = useNavigate()
  const { showError, showSuccess } = useCustomToast()

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsLoading(true)

    try {
      await signup(email, password, fullName)
      showSuccess("Account created successfully", "Please sign in to continue")
      navigate({ to: "/login" })
    } catch (error) {
      showError("Signup failed", "Please try again")
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <Container maxW="md" py={12}>
      <VStack gap={8}>
        <VStack gap={2}>
          <Heading size="xl">Create Account</Heading>
          <Text color="gray.600">Sign up to get started</Text>
        </VStack>

        <Box as="form" onSubmit={handleSubmit} w="100%">
          <Stack gap={4}>
            <VStack gap={2} align="start">
              <Text fontWeight="medium">Full Name</Text>
              <Input
                type="text"
                value={fullName}
                onChange={(e) => setFullName(e.target.value)}
                placeholder="John Doe"
              />
            </VStack>

            <VStack gap={2} align="start">
              <Text fontWeight="medium">Email</Text>
              <Input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="your@email.com"
                required
              />
            </VStack>

            <VStack gap={2} align="start">
              <Text fontWeight="medium">Password</Text>
              <Input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                required
              />
            </VStack>

            <Button type="submit" w="100%" loading={isLoading}>
              Sign Up
            </Button>
          </Stack>
        </Box>

        <Text fontSize="sm" color="gray.600">
          Already have an account?{" "}
          <Text as="span" color="blue.500" cursor="pointer" onClick={() => navigate({ to: "/login" })}>
            Sign in
          </Text>
        </Text>
      </VStack>
    </Container>
  )
}
